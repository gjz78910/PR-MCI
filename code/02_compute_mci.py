"""
Step 2: Compute PR-MCI (Message-Code Inconsistency) scores
Computes both heuristic and embedding similarity to support dual-method PR-MCI.
"""

import pandas as pd
import numpy as np
from pathlib import Path
from datetime import datetime
import warnings
import time
import os

warnings.filterwarnings('ignore')

# Set Hugging Face cache to D drive (if not already set)
if not os.environ.get('HF_HOME'):
    os.environ['HF_HOME'] = r'D:\huggingface'

# ==========================================
# CONFIGURATION
# ==========================================

DATA_DIR = Path("./data")

# Calibrated thresholds from validation (Step 8)
# Optimal thresholds based on 600 manual annotations:
# - Heuristic: threshold=0.61, F1=0.690
# - Embedding (Qwen3-0.6B): threshold=0.324, F1=0.174
# - Embedding (all-mpnet-base-v2, ALTERNATIVE): threshold=0.30, F1=0.158
#   To switch back to all-mpnet-base-v2:
#   1. Change EMBEDDING_MODEL_NAME below to 'all-mpnet-base-v2'
#   2. Change MCI_THRESHOLD_EMBEDDING to 0.30
MCI_THRESHOLD_HEURISTIC = 0.61
MCI_THRESHOLD_EMBEDDING = 0.30

# Heuristic weights (sum to 1.0)
# Rationale for 30%-40%-30% distribution:
# - file_type_consistency (40%): Highest weight because false claims about test/docs/config files
#   are concrete, verifiable inconsistencies that directly mislead reviewers. This is the most
#   objective signal (file exists or doesn't).
# - scope_adequacy (30%): Important but less reliable - brief descriptions can be honest for
#   refactors/chores, and word count is a proxy measure. Still valuable for catching severe
#   understatements (e.g., "minor fix" for 500-line changes).
# - task_type_alignment (30%): Moderate weight because keyword absence is not necessarily
#   a mismatch (PRs may intentionally avoid keywords). However, presence of wrong-task keywords
#   (e.g., "fix" in a feature PR) is a clear signal.
# These weights were chosen based on validation performance and interpretability, with
# file_type_consistency receiving highest weight due to its objectivity and verifiability.
HEURISTIC_WEIGHTS = (0.3, 0.4, 0.3)  # (scope_adequacy, file_type_consistency, task_type_alignment)

# Embedding defaults
EMBEDDING_MODEL_NAME = 'all-mpnet-base-v2'  # 'Qwen/Qwen3-Embedding-0.6B' / 'all-mpnet-base-v2'
EMBEDDING_BATCH_SIZE = 128
EMBEDDING_MAX_CHARS = 1200  # truncate texts for faster embedding on CPU

# ==========================================
# MCI COMPUTATION METHODS
# ==========================================

_TASK_KEYWORDS = {
    'feat': ['add', 'adds', 'added', 'new', 'feature', 'implement', 'create', 'support', 'introduce'],
    'fix': ['fix', 'fixes', 'fixed', 'bug', 'error', 'issue', 'resolve', 'resolved', 'patch', 'correct'],
    'docs': ['doc', 'docs', 'readme', 'comment', 'documentation', 'changelog'],
    'test': ['test', 'tests', 'spec', 'coverage', 'unit', 'integration', 'e2e'],
    'refactor': ['refactor', 'cleanup', 'clean', 'reorganize', 'improve', 'optimize', 'simplify'],
    'chore': ['chore', 'update', 'bump', 'version', 'deps', 'dependency', 'dependencies', 'ci', 'cd']
}


def _scope_adequacy_score(msg: str, churn: int, task_type: str = None) -> float:
    """
    Score how well message length matches code churn.
    Accounts for task type: refactors/chores/docs can be brief but honest.
    """
    msg_len = len(msg.split())
    if churn <= 0:
        return 0.5
    expected_words = int(min(50, max(10, churn / 20)))
    ratio = min(1.0, msg_len / max(1, expected_words))
    
    # Don't penalize brief messages for large refactors/chores/docs
    # These are often honest: "Large refactor" is acceptable for 500-line refactors
    if msg_len < 10 and churn > 100:
        if task_type in ['refactor', 'chore', 'docs']:
            # Brief but honest for these task types
            return min(0.6, ratio)  # Mild penalty, not severe
        else:
            # Suspicious for feat/fix/test
            return 0.2
    return float(ratio)


def _task_type_alignment_score(msg: str, task_type: str) -> float:
    """
    Score task type keyword alignment.
    Absence of keywords is neutral (0.6), not negative (0.4).
    Some PRs intentionally avoid keywords: "Improve scheduler stability" (no "fix" keyword).
    """
    kws = _TASK_KEYWORDS.get(task_type, [])
    if not kws:
        return 0.5
    msg_has = any(kw in msg for kw in kws)
    if msg_has:
        return 0.9
    # Neutral baseline: absence of keywords is not a mismatch
    # File/scope checks will catch real issues
    return 0.6


def _file_type_consistency_score(msg: str, row: pd.Series) -> float:
    # Message mentions (simple surface cues)
    mentions_tests = any(k in msg for k in ['test', 'tests', 'unit', 'integration', 'coverage', 'spec', 'e2e'])
    mentions_docs = any(k in msg for k in ['doc', 'docs', 'readme', 'documentation', 'changelog'])
    mentions_config = any(k in msg for k in ['config', 'ci', 'cd', 'workflow', 'yaml', 'yml', 'json', 'toml', 'deps', 'dependency', 'dependencies'])

    has_tests = int(row.get('files_test_count', 0)) > 0
    has_docs = int(row.get('files_docs_count', 0)) > 0
    has_config = int(row.get('files_config_count', 0)) > 0

    def score_one(has_type: bool, mentions_type: bool) -> float:
        if has_type and mentions_type:
            return 1.0
        if has_type and not mentions_type:
            return 0.6  # omission
        if not has_type and mentions_type:
            return 0.2  # false claim
        return 0.8  # neutral

    scores = [
        score_one(has_tests, mentions_tests),
        score_one(has_docs, mentions_docs),
        score_one(has_config, mentions_config),
    ]
    return float(np.mean(scores))


def compute_mci_heuristic_similarity(df: pd.DataFrame) -> pd.Series:
    print("\n[1] Computing heuristic similarity...")
    df_local = df.copy()
    df_local['pr_message_lower'] = df_local['pr_message'].fillna('').astype(str).str.lower()

    total = len(df_local)
    sims = []
    print(f"       Processing {total:,} PRs...")

    w_scope, w_filetypes, w_task = HEURISTIC_WEIGHTS

    for idx, (_, row) in enumerate(df_local.iterrows()):
        if idx % 5000 == 0:
            print(f"       Progress: {idx:,}/{total:,} ({idx/total*100:.1f}%)")

        msg = row['pr_message_lower']
        churn = int(row.get('total_churn', 0))
        task = str(row.get('task_type', ''))

        scope_score = _scope_adequacy_score(msg, churn, task_type=task)
        filetype_score = _file_type_consistency_score(msg, row)
        task_score = _task_type_alignment_score(msg, task)

        sim = float(np.average([scope_score, filetype_score, task_score], weights=[w_scope, w_filetypes, w_task]))
        sims.append(sim)

    return pd.Series(sims, index=df.index, name='similarity_heuristic')


def compute_mci_embedding(df: pd.DataFrame) -> pd.DataFrame:
    """
    Compute PR-MCI scores using sentence embeddings.
    More accurate but slower, requires sentence-transformers.
    """
    print("\n[2] Computing embedding similarity...")
    
    try:
        from sentence_transformers import SentenceTransformer
        import torch
        from tqdm import tqdm
    except ImportError:
        print("       sentence-transformers not available; skipping embedding similarity")
        df = df.copy()
        df['similarity_embedding'] = np.nan
        return df
    
    df = df.copy()
    total = len(df)

    # NOTE: We intentionally do NOT load raw patches for embedding
    # We use patch_representation (high-level intent summary) to match the abstraction level
    # of PR messages, avoiding length bias and semantic dilution from raw diff content
    
    print(f"       Loading embedding model: {EMBEDDING_MODEL_NAME}")
    print("       Note: first run may download model files and can appear 'stuck' for a few minutes.")
    t0 = time.time()
    model = SentenceTransformer(EMBEDDING_MODEL_NAME)
    try:
        device = str(model.device)
    except Exception:
        device = 'unknown'
    print(f"       Model ready (device={device}, load_time={time.time() - t0:.1f}s)")
    
    # Prepare texts
    # IMPORTANT: Always use patch intent representation, never raw patches
    # This ensures we compare PR messages (high-level intent) with patch summaries (high-level intent)
    # at the same abstraction level, avoiding length bias and semantic dilution
    print("       Preparing texts...")
    if 'patch_representation' in df.columns:
        # Use canonical patch intent representation (always available from 01_prepare_data.py)
        df['patch_repr_for_embed'] = df['patch_representation'].fillna('').astype(str)
    else:
        # Fallback: generate canonical format (should rarely happen)
        # Use deterministic format without file_paths to avoid noise
        df['patch_repr_for_embed'] = df.apply(lambda row:
            f"Task: {row.get('task_type', 'unknown')}. "
            f"Scope: {int(row.get('files_changed', 0))} files, "
            f"+{int(row.get('additions', 0))}/-{int(row.get('deletions', 0))} lines. "
            f"Touched: " +
            ("src " if int(row.get('files_src_count', 0)) > 0 else "") +
            ("tests " if int(row.get('files_test_count', 0)) > 0 else "") +
            ("docs " if int(row.get('files_docs_count', 0)) > 0 else "") +
            ("config " if int(row.get('files_config_count', 0)) > 0 else ""),
            axis=1
        ).str.strip()
    
    # Compute embeddings with progress bars (fast + visible)
    print("       Encoding PR messages (progress)...")
    t1 = time.time()
    pr_texts_all = df['pr_message'].fillna('').astype(str).str.slice(0, EMBEDDING_MAX_CHARS).tolist()
    pr_emb = model.encode(
        pr_texts_all,
        batch_size=EMBEDDING_BATCH_SIZE,
        show_progress_bar=True,
        convert_to_numpy=True,
        normalize_embeddings=True,
    )
    print(f"       Done PR messages (time={time.time() - t1:.1f}s)")

    print("       Encoding patch representations (progress)...")
    t2 = time.time()
    code_texts_all = df['patch_repr_for_embed'].fillna('').astype(str).str.slice(0, EMBEDDING_MAX_CHARS).tolist()
    code_emb = model.encode(
        code_texts_all,
        batch_size=EMBEDDING_BATCH_SIZE,
        show_progress_bar=True,
        convert_to_numpy=True,
        normalize_embeddings=True,
    )
    print(f"       Done patch representations (time={time.time() - t2:.1f}s)")

    # Cosine similarity for normalized vectors: dot product row-wise
    # similarity in [-1, 1], but should be [0, 1] for these texts in practice
    print("       Computing cosine similarities...")
    t3 = time.time()
    similarities = np.sum(pr_emb * code_emb, axis=1).astype(float).tolist()
    print(f"       Done similarities (time={time.time() - t3:.1f}s)")
    
    df['similarity_embedding'] = similarities
    
    print(f"       Done! Processed {total:,} PRs")
    
    return df


# ==========================================
# MAIN
# ==========================================

def main(use_embedding=False):
    print("=" * 70)
    print("  Step 2: Compute PR-MCI Scores")
    print(f"  Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 70)
    
    # Load prepared data
    input_path = DATA_DIR / 'prepared_pr_data.csv'
    print(f"\n[0] Loading prepared data from: {input_path}")
    
    if not input_path.exists():
        print("ERROR: prepared_pr_data.csv not found!")
        print("       Please run 01_prepare_data.py first.")
        return None
    
    df = pd.read_csv(input_path)
    print(f"       Loaded {len(df):,} PRs")

    # Optional quick mode (truncate for fast iteration)
    if getattr(main, "_limit", None) is not None:
        limit = int(main._limit)
        if limit > 0 and limit < len(df):
            df = df.head(limit).copy()
            print(f"       Quick mode enabled: using first {len(df):,} PRs")
    
    # Compute heuristic similarity (always)
    df['similarity_heuristic'] = compute_mci_heuristic_similarity(df)
    df['mci_score_heuristic'] = 1 - df['similarity_heuristic']
    df['high_mci_heuristic'] = df['similarity_heuristic'] < MCI_THRESHOLD_HEURISTIC

    # Compute embedding similarity (optional but recommended)
    if use_embedding:
        df = compute_mci_embedding(df)
        df['mci_score_embedding'] = 1 - df['similarity_embedding']
        df['high_mci_embedding'] = df['similarity_embedding'] < MCI_THRESHOLD_EMBEDDING
    else:
        df['similarity_embedding'] = np.nan
        df['mci_score_embedding'] = np.nan
        df['high_mci_embedding'] = False

    # Agreement flags
    df['high_mci_both'] = (df['high_mci_heuristic'] == True) & (df['high_mci_embedding'] == True)
    df['high_mci_either'] = (df['high_mci_heuristic'] == True) | (df['high_mci_embedding'] == True)

    # Backward compatible columns (for legacy scripts): default to conservative `high_mci_both` when embedding is enabled,
    # otherwise fall back to heuristic only.
    if use_embedding:
        df['similarity'] = df['similarity_embedding']
        df['mci_score'] = df['mci_score_embedding']
        df['high_mci'] = df['high_mci_both']
    else:
        df['similarity'] = df['similarity_heuristic']
        df['mci_score'] = df['mci_score_heuristic']
        df['high_mci'] = df['high_mci_heuristic']
    
    # Summary statistics
    print("\n[3] MCI Score Statistics:")
    print(f"       Heuristic: mean={df['similarity_heuristic'].mean():.3f}, median={df['similarity_heuristic'].median():.3f}, std={df['similarity_heuristic'].std():.3f}")
    if use_embedding:
        print(f"       Embedding:  mean={df['similarity_embedding'].mean():.3f}, median={df['similarity_embedding'].median():.3f}, std={df['similarity_embedding'].std():.3f}")
        print(f"       High-MCI (both): {df['high_mci_both'].sum():,} ({df['high_mci_both'].mean()*100:.1f}%)")
        print(f"       High-MCI (either): {df['high_mci_either'].sum():,} ({df['high_mci_either'].mean()*100:.1f}%)")
    else:
        print(f"       High-MCI (heuristic): {df['high_mci_heuristic'].sum():,} ({df['high_mci_heuristic'].mean()*100:.1f}%)")
    
    print("\n       By Agent (primary flag):")
    for agent in df['agent'].unique():
        agent_df = df[df['agent'] == agent]
        flag = 'high_mci_both' if use_embedding else 'high_mci_heuristic'
        high_mci_rate = agent_df[flag].mean() * 100
        print(f"         {agent}: {high_mci_rate:.1f}% high-MCI")
    
    print("\n       By Task Type (primary flag):")
    for task in df['task_type'].unique():
        task_df = df[df['task_type'] == task]
        flag = 'high_mci_both' if use_embedding else 'high_mci_heuristic'
        high_mci_rate = task_df[flag].mean() * 100
        print(f"         {task}: {high_mci_rate:.1f}% high-MCI")
    
    # Save MCI scores separately: heuristic and embedding in different files
    # This allows running them independently and keeps files focused
    
    # Always save heuristic scores
    heuristic_cols = ['id', 'similarity_heuristic', 'mci_score_heuristic', 'high_mci_heuristic']
    heuristic_df = df[heuristic_cols].copy()
    heuristic_path = DATA_DIR / 'mci_scores_heuristic.csv'
    heuristic_df.to_csv(heuristic_path, index=False)
    print(f"\n[4] Saved heuristic MCI scores to: {heuristic_path}")
    print(f"       Columns: {list(heuristic_df.columns)}")
    
    # Save embedding scores only if computed
    if use_embedding:
        embedding_cols = ['id', 'similarity_embedding', 'mci_score_embedding', 'high_mci_embedding']
        embedding_df = df[embedding_cols].copy()
        embedding_path = DATA_DIR / 'mci_scores_embedding.csv'
        embedding_df.to_csv(embedding_path, index=False)
        print(f"       Saved embedding MCI scores to: {embedding_path}")
        print(f"       Columns: {list(embedding_df.columns)}")
        
        # Save agreement flags separately (requires both methods)
        agreement_cols = ['id', 'high_mci_both', 'high_mci_either']
        agreement_df = df[agreement_cols].copy()
        agreement_path = DATA_DIR / 'mci_scores_agreement.csv'
        agreement_df.to_csv(agreement_path, index=False)
        print(f"       Saved agreement flags to: {agreement_path}")
        print(f"       Columns: {list(agreement_df.columns)}")
    
    print(f"\n       Note: Raw features remain in prepared_pr_data.csv (join on 'id' when needed)")
    
    print("\n" + "=" * 70)
    print("  MCI Computation Complete!")
    print(f"  Finished: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 70)
    
    return df


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument('--embedding', action='store_true', 
                        help='Use embedding-based MCI (slower but more accurate)')
    parser.add_argument('--limit', type=int, default=None,
                        help='Quick mode: only compute on first N PRs (for testing/debugging).')
    parser.add_argument('--batch-size', type=int, default=EMBEDDING_BATCH_SIZE,
                        help='Embedding batch size (higher=faster but more memory).')
    parser.add_argument('--model', type=str, default=EMBEDDING_MODEL_NAME,
                        help='Sentence-Transformers model name for embedding similarity.')
    parser.add_argument('--max-chars', type=int, default=EMBEDDING_MAX_CHARS,
                        help='Truncate PR/patch texts to first N characters for embedding (speed/memory control).')
    args = parser.parse_args()

    # Bind CLI args into module-level config for visibility
    if args.limit is not None:
        main._limit = args.limit
    EMBEDDING_BATCH_SIZE = int(args.batch_size)
    EMBEDDING_MODEL_NAME = str(args.model)
    EMBEDDING_MAX_CHARS = int(args.max_chars)
    
    df = main(use_embedding=args.embedding)

