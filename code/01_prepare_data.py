"""
Step 1: Load AIDev dataset and prepare analysis data
This script loads from HuggingFace and saves processed CSVs for subsequent analysis.
Run this once to prepare the data.
"""

import pandas as pd
from datasets import load_dataset
from pathlib import Path
from datetime import datetime
import warnings
import re

warnings.filterwarnings('ignore')

# Language detection for PR descriptions
try:
    from langdetect import detect, LangDetectException
    LANGDETECT_AVAILABLE = True
except ImportError:
    LANGDETECT_AVAILABLE = False
    print("Warning: langdetect not available. Language filtering will be skipped.")

# ==========================================
# CONFIGURATION
# ==========================================

DATA_DIR = Path("./data")
DATA_DIR.mkdir(parents=True, exist_ok=True)

AGENTS = ['Claude_Code', 'Copilot', 'OpenAI_Codex', 'Cursor', 'Devin']
TASK_TYPES = ['feat', 'fix', 'docs', 'test', 'refactor', 'chore']
TASK_CONFIDENCE_THRESHOLD = 0.8

# Data filters
FILTERS = {
    'closed_prs_only': True,      # Only closed PRs (exclude open)
    'english_only': True,         # English-only PR descriptions
    'license_filter': True,       # MIT or Apache 2.0 licenses only
}


# ==========================================
# HELPERS
# ==========================================

_TEST_RE = re.compile(r'(^|/)(__tests__|test|tests|spec|specs)(/|$)')
_DOCS_RE = re.compile(r'(^|/)(docs?|documentation)(/|$)')
_CONFIG_RE = re.compile(r'(^|/)(\.github/workflows|ci|config)(/|$)')


def _safe_lower(x) -> str:
    return str(x).lower() if pd.notna(x) else ''


def _is_test_path(path_lower: str) -> bool:
    if not path_lower:
        return False
    if _TEST_RE.search(path_lower):
        return True
    return any(path_lower.endswith(s) for s in (
        '_test.py', '_tests.py', '.spec.js', '.spec.ts', '.test.js', '.test.ts'
    ))


def _is_docs_path(path_lower: str) -> bool:
    if not path_lower:
        return False
    if 'readme' in path_lower:
        return True
    if _DOCS_RE.search(path_lower):
        return True
    return any(path_lower.endswith(s) for s in ('.md', '.rst', '.adoc', '.txt'))


def _is_config_path(path_lower: str) -> bool:
    if not path_lower:
        return False
    if _CONFIG_RE.search(path_lower):
        return True
    base = path_lower.split('/')[-1]
    if base in {
        'pyproject.toml', 'package.json', 'package-lock.json', 'yarn.lock',
        'requirements.txt', 'environment.yml', 'setup.cfg', 'tox.ini',
        'pom.xml', 'build.gradle', 'gradle.properties', 'composer.json',
        '.gitignore', '.gitattributes'
    }:
        return True
    return any(path_lower.endswith(s) for s in (
        '.yml', '.yaml', '.json', '.toml', '.ini', '.cfg', '.conf', '.properties', '.lock'
    ))


def _file_ext(path_lower: str) -> str:
    if not path_lower or '/' in path_lower and path_lower.endswith('/'):
        return ''
    name = path_lower.split('/')[-1]
    if '.' not in name:
        return ''
    return '.' + name.split('.')[-1]


def extract_repo_identifier(url: str) -> str:
    """
    Extract 'owner/repo' from GitHub URL
    Works with both API URLs and web URLs
    """
    if pd.isna(url):
        return None
    
    # API URL format: https://api.github.com/repos/owner/repo
    api_match = re.search(r'api\.github\.com/repos/([^/]+/[^/]+)', url)
    if api_match:
        return api_match.group(1).lower()
    
    # Web URL format: https://github.com/owner/repo
    web_match = re.search(r'github\.com/([^/]+/[^/]+)', url)
    if web_match:
        return web_match.group(1).split('/pull/')[0].lower()
    
    return None

# ==========================================
# MAIN
# ==========================================

def main():
    print("=" * 70)
    print("  Step 1: Prepare AIDev Dataset")
    print(f"  Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 70)
    
    # --------------------------------------
    # 1. Load pull_request table
    # --------------------------------------
    print("\n[1/6] Loading pull_request table...")
    ds_pr = load_dataset("hao-li/AIDev", "pull_request", split="train")
    df_pr = ds_pr.to_pandas()
    print(f"       Loaded {len(df_pr):,} pull requests")
    print(f"       Agents: {df_pr['agent'].value_counts().to_dict()}")
    
    # Filter by agent
    df_pr = df_pr[df_pr['agent'].isin(AGENTS)].copy()
    print(f"       After agent filter: {len(df_pr):,} PRs")
    
    # --------------------------------------
    # 2. Load pr_task_type table
    # --------------------------------------
    print("\n[2/6] Loading pr_task_type table...")
    ds_task = load_dataset("hao-li/AIDev", "pr_task_type", split="train")
    df_task = ds_task.to_pandas()
    print(f"       Loaded {len(df_task):,} task type records")
    
    # Filter by confidence
    df_task = df_task[df_task['confidence'] >= TASK_CONFIDENCE_THRESHOLD].copy()
    df_task = df_task.rename(columns={'type': 'task_type', 'id': 'task_pr_id'})
    print(f"       After confidence filter: {len(df_task):,}")
    
    # Merge with PRs
    print("       Merging task types with PRs...")
    before_merge = len(df_pr)
    df = df_pr.merge(
        df_task[['task_pr_id', 'task_type', 'confidence']],
        left_on='id', right_on='task_pr_id', how='left'
    )
    after_merge = len(df)
    print(f"       After merge: {after_merge:,} PRs (some PRs may have multiple task types)")
    
    # Filter to only valid task types
    before_task_filter = len(df)
    df = df[df['task_type'].isin(TASK_TYPES)].copy()
    print(f"       After task type filter (keeping only: {', '.join(TASK_TYPES)}): {before_task_filter:,} → {len(df):,} PRs (excluded {before_task_filter - len(df):,} PRs with invalid/missing task types)")
    
    # Filter: Non-empty PR title or body
    before_desc = len(df)
    df['has_title'] = df['title'].fillna('').astype(str).str.strip() != ''
    df['has_body'] = df['body'].fillna('').astype(str).str.strip() != ''
    df = df[df['has_title'] | df['has_body']].copy()
    # Drop temporary columns
    df = df.drop(columns=['has_title', 'has_body'])
    print(f"       Non-empty title or body: {before_desc:,} → {len(df):,} PRs")
    
    empty_body_count = (df['body'].fillna('').astype(str).str.strip() == '').sum()
    print(f"       PRs with empty body (using title only): {empty_body_count:,} ({empty_body_count/len(df)*100:.1f}%)")

    # --------------------------------------
    # 3. Load and aggregate commit details
    # --------------------------------------
    print("\n[3/6] Loading pr_commit_details table...")
    ds_commits = load_dataset("hao-li/AIDev", "pr_commit_details", split="train")
    df_commits = ds_commits.to_pandas()
    print(f"       Loaded {len(df_commits):,} commit records")
    
    # Get unique PR IDs we need
    needed_pr_ids = set(df['id'].unique())
    df_commits = df_commits[df_commits['pr_id'].isin(needed_pr_ids)].copy()
    print(f"       After filtering to needed PRs: {len(df_commits):,} commit records")
    
    print("       Aggregating commits per PR...")
    
    commit_stats = df_commits.groupby('pr_id').agg({
        'additions': 'sum',
        'deletions': 'sum',
        'filename': 'nunique',
        'sha': 'nunique'
    }).reset_index()
    commit_stats.columns = ['pr_id', 'additions', 'deletions', 'files_changed', 'commit_count']
    commit_stats['total_churn'] = commit_stats['additions'] + commit_stats['deletions']
    print(f"       Aggregated commits for {len(commit_stats):,} PRs")
    
    # File-type statistics per PR (unique filenames)
    print("       Computing file-type statistics (src/test/docs/config)...")
    df_files = df_commits[['pr_id', 'filename']].dropna().drop_duplicates()
    df_files['filename_lower'] = df_files['filename'].astype(str).str.replace('\\', '/', regex=False).str.lower()
    df_files['is_test'] = df_files['filename_lower'].map(_is_test_path)
    df_files['is_docs'] = df_files['filename_lower'].map(_is_docs_path)
    df_files['is_config'] = df_files['filename_lower'].map(_is_config_path)
    df_files['is_src'] = ~(df_files['is_test'] | df_files['is_docs'] | df_files['is_config'])
    df_files['ext'] = df_files['filename_lower'].map(_file_ext)

    file_type_counts = df_files.groupby('pr_id').agg(
        files_src_count=('is_src', 'sum'),
        files_test_count=('is_test', 'sum'),
        files_docs_count=('is_docs', 'sum'),
        files_config_count=('is_config', 'sum'),
    ).reset_index()

    # Simple extension stats: top extensions in the PR (up to 5)
    def _top_exts(ext_series: pd.Series) -> str:
        exts = [e for e in ext_series.tolist() if e]
        if not exts:
            return ''
        counts = pd.Series(exts).value_counts().head(5)
        return '|'.join([f"{idx}:{int(val)}" for idx, val in counts.items()])

    ext_stats = df_files.groupby('pr_id')['ext'].apply(_top_exts).reset_index()
    ext_stats.columns = ['pr_id', 'file_exts_top5']

    # Get all file paths per PR
    print("       Collecting file paths...")
    file_paths = df_commits.groupby('pr_id')['filename'].apply(
        lambda x: '|'.join([str(f) for f in x.dropna().unique()])
    ).reset_index()
    file_paths.columns = ['pr_id', 'file_paths']
    
    # Get all patches per PR
    print("       Collecting patch diffs...")
    patch_samples = df_commits.groupby('pr_id')['patch'].apply(
        lambda x: '\n---FILE---\n'.join([str(p) for p in x if pd.notna(p)])
    ).reset_index()
    patch_samples.columns = ['pr_id', 'patch']
    
    # Merge all commit data
    commit_data = commit_stats.merge(file_paths, on='pr_id', how='left')
    commit_data = commit_data.merge(patch_samples, on='pr_id', how='left')
    commit_data = commit_data.merge(file_type_counts, on='pr_id', how='left')
    commit_data = commit_data.merge(ext_stats, on='pr_id', how='left')
    
    # Merge with main df
    df = df.merge(commit_data, left_on='id', right_on='pr_id', how='left', suffixes=('', '_commit'))
    print(f"       PRs with commit data: {df['additions'].notna().sum():,}")
    
    # --------------------------------------
    # 4. Load and aggregate reviews
    # --------------------------------------
    print("\n[4/6] Loading pr_reviews table...")
    ds_reviews = load_dataset("hao-li/AIDev", "pr_reviews", split="train")
    df_reviews = ds_reviews.to_pandas()
    print(f"       Loaded {len(df_reviews):,} review records")
    
    # Filter to needed PRs
    df_reviews = df_reviews[df_reviews['pr_id'].isin(needed_pr_ids)].copy()
    print(f"       After filtering: {len(df_reviews):,} reviews")
    
    # Aggregate
    print("       Aggregating reviews per PR...")
    review_agg = df_reviews.groupby('pr_id').agg({
        'id': 'count'
    }).reset_index()
    review_agg.columns = ['pr_id', 'review_count']
    
    df = df.merge(review_agg, left_on='id', right_on='pr_id', how='left', suffixes=('', '_review'))
    print(f"       PRs with reviews: {(df['review_count'] > 0).sum():,}")
    
    # --------------------------------------
    # 5. Load and aggregate comments
    # --------------------------------------
    print("\n[5/6] Loading pr_review_comments_v2 table...")
    ds_comments = load_dataset("hao-li/AIDev", "pr_review_comments_v2", split="train")
    df_comments = ds_comments.to_pandas()
    print(f"       Loaded {len(df_comments):,} comment records")
    
    # Link comments to PRs through reviews
    print("       Linking comments to PRs via reviews...")
    review_pr_map = df_reviews[['id', 'pr_id']].drop_duplicates()
    df_comments = df_comments.merge(
        review_pr_map,
        left_on='pull_request_review_id',
        right_on='id',
        how='left',
        suffixes=('', '_review')
    )
    
    # Filter to needed PRs
    df_comments = df_comments[df_comments['pr_id'].isin(needed_pr_ids)].copy()
    print(f"       After filtering: {len(df_comments):,} comments")
    
    # Aggregate
    print("       Aggregating comments per PR...")
    comment_agg = df_comments.groupby('pr_id').size().reset_index(name='comment_count')
    
    df = df.merge(comment_agg, left_on='id', right_on='pr_id', how='left', suffixes=('', '_comment'))
    print(f"       PRs with comments: {(df['comment_count'] > 0).sum():,}")
    
    # --------------------------------------
    # 6. Final processing and filtering
    # --------------------------------------
    print("\n[6/6] Final processing and filtering...")
    
    # Parse datetime columns
    for col in ['created_at', 'closed_at', 'merged_at']:
        if col in df.columns:
            df[col] = pd.to_datetime(df[col], utc=True, errors='coerce')
    
    # Compute time metrics
    df['time_to_merge_hours'] = (
        (df['merged_at'] - df['created_at']).dt.total_seconds() / 3600
    )
    df['time_to_close_hours'] = (
        (df['closed_at'] - df['created_at']).dt.total_seconds() / 3600
    )
    
    # --------------------------------------
    # Apply filters
    # --------------------------------------
    print("\nApplying filters...")
    
    # Filter: Closed PRs only
    if FILTERS['closed_prs_only']:
        before_state = len(df)
        if 'state' in df.columns:
            df = df[df['state'] == 'closed'].copy()
            print(f"       Closed PRs only: {before_state:,} → {len(df):,} PRs (excluded {before_state - len(df):,} open PRs)")
        else:
            print("       Warning: 'state' column not found, skipping closed PR filter")
    
    # Filter: English-only PR descriptions
    if FILTERS['english_only']:
        if LANGDETECT_AVAILABLE:
            before_lang = len(df)
            print("       Detecting language for PR descriptions (this may take a while)...")
            df['pr_message_lang'] = df['pr_message'].apply(
                lambda x: detect(str(x)) if pd.notna(x) and str(x).strip() else 'unknown'
            )
            df = df[df['pr_message_lang'] == 'en'].copy()
            print(f"       English-only PRs: {before_lang:,} → {len(df):,} PRs (excluded {before_lang - len(df):,} non-English PRs)")
            # Drop language column after filtering
            df = df.drop(columns=['pr_message_lang'])
        else:
            print("       Warning: Language detection not available, skipping language filter")
    
    # Filter: MIT or Apache 2.0 licenses only
    if FILTERS['license_filter']:
        print("       Checking for repository license information...")
        try:
            ds_repos = load_dataset("hao-li/AIDev", "repository", split="train")
            df_repos = ds_repos.to_pandas()
            print(f"       Loaded {len(df_repos):,} repository records")
        
            # Extract repo identifier from PR data
            if 'repo_url' in df.columns:
                df['repo_identifier'] = df['repo_url'].apply(extract_repo_identifier)
            else:
                print("       Warning: repo_url not available for license matching")
                raise ValueError("repo_url column missing")
            
            # Extract repo identifier from repository table
            if 'url' in df_repos.columns:
                df_repos['repo_identifier'] = df_repos['url'].apply(extract_repo_identifier)
            elif 'full_name' in df_repos.columns:
                df_repos['repo_identifier'] = df_repos['full_name'].str.lower()
            else:
                print("       Warning: Cannot determine repository identifier column in repository table")
                raise ValueError("Cannot extract repo identifier from repository table")
            
            # Get license column (may vary)
            license_col = None
            for col in ['license', 'license_name', 'spdx_id', 'license_spdx_id']:
                if col in df_repos.columns:
                    license_col = col
                    break
            
            if license_col is None:
                # Try to extract from nested structure
                if 'license' in df_repos.columns:
                    try:
                        df_repos['license_name'] = df_repos['license'].apply(
                            lambda x: x.get('name', 'Unknown') if isinstance(x, dict) else str(x) if pd.notna(x) else 'Unknown'
                        )
                        license_col = 'license_name'
                    except:
                        print("       Warning: Could not extract license from nested structure")
                        raise ValueError("Cannot extract license information")
                else:
                    print("       Warning: License column not found in repository table")
                    raise ValueError("No license column found")
            
            # Merge with repository data to get licenses
            before_license = len(df)
            df_merged = df.merge(
                df_repos[['repo_identifier', license_col]].drop_duplicates(subset=['repo_identifier']),
                on='repo_identifier',
                how='left',
                suffixes=('', '_repo')
            )
            
            # Check how many have license info
            has_license = df_merged[license_col].notna().sum()
            print(f"       PRs with license information: {has_license:,} out of {before_license:,}")
            
            # Show license distribution for debugging
            if has_license > 0:
                license_dist = df_merged[df_merged[license_col].notna()][license_col].value_counts().head(10)
                print(f"       Top 10 licenses found: {dict(license_dist)}")
            
            # Filter to MIT or Apache 2.0 (case-insensitive)
            df_merged['license_normalized'] = df_merged[license_col].astype(str).str.strip().str.lower()
            
            mit_pattern = r'.*mit.*'
            apache_pattern = r'.*apache.*2\.?0?.*'
            
            df_merged['is_allowed_license'] = (
                df_merged['license_normalized'].str.contains(mit_pattern, case=False, na=False, regex=True) |
                df_merged['license_normalized'].str.contains(apache_pattern, case=False, na=False, regex=True)
            )
            
            # Count how many match
            matched_count = df_merged['is_allowed_license'].sum()
            print(f"       PRs matching MIT/Apache pattern: {matched_count:,} out of {before_license:,}")
            
            df = df_merged[df_merged['is_allowed_license']].copy()
            
            print(f"       MIT/Apache 2.0 licensed repositories: {before_license:,} → {len(df):,} PRs (excluded {before_license - len(df):,} PRs)")
            
            # Drop temporary columns
            df = df.drop(columns=['repo_identifier', license_col, 'license_normalized', 'is_allowed_license'], errors='ignore')
        
        except Exception as e:
            print(f"       Warning: Could not load repository table for license filtering: {e}")
            print("       License filtering skipped (may need to fetch from GitHub API)")
            # Drop repo_identifier if it was added
            df = df.drop(columns=['repo_identifier'], errors='ignore')
    
    # Fill NaN values
    fill_cols = ['additions', 'deletions', 'total_churn', 'files_changed', 
                 'commit_count', 'review_count', 'comment_count']
    for col in fill_cols:
        if col in df.columns:
            df[col] = df[col].fillna(0).astype(int)
    
    # Create outcome variables
    df['is_merged'] = df['merged_at'].notna()
    
    # Combine title and body for PR message
    df['pr_message'] = (
        df['title'].fillna('').astype(str) + ' ' + 
        df['body'].fillna('').astype(str)
    ).str.strip()

    # Create patch representation
    if len(df) > 0:
        for c in ['files_src_count', 'files_test_count', 'files_docs_count', 'files_config_count']:
            if c in df.columns:
                df[c] = df[c].fillna(0).astype(int)
            else:
                df[c] = 0
        df['patch_representation'] = df.apply(
            lambda row:
                f"Task: {row.get('task_type', 'unknown')}. "
                f"Files: src/{int(row.get('files_src_count', 0))}, "
                f"tests/{int(row.get('files_test_count', 0))}, "
                f"docs/{int(row.get('files_docs_count', 0))}, "
                f"config/{int(row.get('files_config_count', 0))}. "
                f"Scope: {int(row.get('files_changed', 0))} files, "
                f"+{int(row.get('additions', 0))}/-{int(row.get('deletions', 0))} lines.",
            axis=1
        ).astype(str)
    else:
        # Empty dataframe - create empty column
        df['patch_representation'] = ''
    
    if len(df) == 0:
        print("\n" + "=" * 70)
        print("  WARNING: All PRs were filtered out!")
        print("=" * 70)
        return pd.DataFrame()
    
    # Save patch content to separate parquet
    print("\nSaving patch content to separate parquet...")
    patch_output_path = DATA_DIR / 'prepared_pr_patches.parquet'
    # Only save if columns exist
    patch_cols = ['id', 'file_paths', 'patch']
    available_patch_cols = [c for c in patch_cols if c in df.columns]
    if available_patch_cols:
        patch_df = df[available_patch_cols].copy()
        patch_df.to_parquet(patch_output_path, index=False)
        print(f"       Saved patch data to: {patch_output_path}")
    else:
        print("       Warning: Patch columns not available, skipping patch save")

    # Select columns to keep
    columns_to_keep = [
        'id', 'number', 'agent', 'task_type', 'title', 'body', 'pr_message',
        'state', 'created_at', 'closed_at', 'merged_at',
        'additions', 'deletions', 'total_churn', 'files_changed', 'commit_count',
        'file_paths',
        'files_src_count', 'files_test_count', 'files_docs_count', 'files_config_count',
        'file_exts_top5',
        'patch_representation',
        'review_count', 'comment_count',
        'time_to_merge_hours', 'time_to_close_hours', 'is_merged',
        'html_url', 'repo_url'
    ]
    
    # Filter to existing columns
    columns_to_keep = [c for c in columns_to_keep if c in df.columns]
    df = df[columns_to_keep].copy()
    
    # Save
    output_path = DATA_DIR / 'prepared_pr_data.csv'
    df.to_csv(output_path, index=False)
    print(f"\n       Saved prepared dataset to: {output_path}")
    
    # Summary
    print("\n" + "=" * 70)
    print("  Data Preparation Complete!")
    print("=" * 70)
    print(f"\nDataset Summary:")
    print(f"  Total PRs: {len(df):,}")
    print(f"\n  By Agent:")
    for agent, count in df['agent'].value_counts().items():
        print(f"    {agent}: {count:,}")
    print(f"\n  By Task Type:")
    for task, count in df['task_type'].value_counts().items():
        print(f"    {task}: {count:,}")
    print(f"\n  PRs with reviews: {(df['review_count'] > 0).sum():,} ({(df['review_count'] > 0).mean()*100:.1f}%)")
    print(f"  PRs merged: {df['is_merged'].sum():,} ({df['is_merged'].mean()*100:.1f}%)")
    print(f"\n  Output: {output_path}")
    print(f"  Finished: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    return df


if __name__ == "__main__":
    df = main()

