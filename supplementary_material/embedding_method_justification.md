# Embedding Method Justification and Implementation Details

This document justifies the selection of Qwen3-Embedding-0.6B, details the implementation of embedding and agreement methods, compares them with the heuristic method, and analyzes why the embedding method underperformed.

## Overview

We evaluated three methods for computing PR-MCI scores:

1. **Heuristic Method**: Rule-based approach combining scope adequacy, file-type consistency, and task-type alignment
2. **Embedding Method**: Semantic similarity using Qwen3-Embedding-0.6B
3. **Agreement Method**: Requires both methods to agree on high-MCI classification

## Justification for Qwen3-Embedding-0.6B Selection

### Leaderboard Performance

Qwen3-Embedding-0.6B was selected based on:
- Strong performance on MTEB (Massive Text Embedding Benchmark) leaderboard (https://huggingface.co/spaces/mteb/leaderboard)
- 600 million parameters providing a balance between performance and efficiency
- Optimization for code retrieval and semantic search tasks

### Computational Efficiency

Given our dataset size (23,247 PRs), efficiency was critical:
- Lightweight architecture (0.6B parameters) enables fast inference
- Supports efficient batch processing
- Runs efficiently on CPU without requiring GPU

### Availability

- Readily available through HuggingFace and `sentence-transformers` library
- Well-documented with active community support

## Implementation Details

### Embedding Method

**Setup**: Implementation in `code/02_compute_mci.py`

**Process**:
1. Load Qwen3-Embedding-0.6B model via SentenceTransformer
2. Prepare texts: PR messages and patch representations (high-level summaries, not raw diffs)
3. Embed both texts with batch size 128, truncate to 1200 characters
4. Normalize embeddings and compute cosine similarity

**Key Design Decision**: We use patch representations (high-level summaries) rather than raw patch diffs to match the abstraction level of PR messages, avoiding length bias.

**Configuration**:
- Batch size: 128
- Max characters: 1200
- Model: Qwen3-Embedding-0.6B (evaluated during validation)

### Agreement Method

**Logic**: Requires both heuristic and embedding methods to agree that a PR has high-MCI.

**Thresholds**: Uses optimal thresholds from validation (heuristic: 0.61, embedding: 0.30), both determined by optimizing F1 on 600 manually annotated PRs.

## Method Comparison

### Heuristic Method

Combines three weighted components:

1. **Scope Adequacy (30%)**: Checks if description length matches code churn, accounting for task type (refactors/chores can be brief)
2. **File-Type Consistency (40%)**: Verifies if mentioned file types (tests, docs, config) match actual changes
3. **Task-Type Alignment (30%)**: Checks if description keywords match the task type

**Optimal Threshold**: 0.61

### Embedding Method

Uses semantic similarity between PR messages and patch representations via Qwen3-Embedding-0.6B.

**Optimal Threshold**: 0.30

### Agreement Method

Conservative approach requiring both methods to agree, using their optimal thresholds.

## Validation Results

Validation on 600 manually annotated PRs (inter-rater agreement κ = 0.892):

| Method | Precision | Recall | F1-Score | Threshold |
|--------|-----------|--------|----------|-----------|
| **Heuristic** | 0.742 | 0.548 | **0.630** | 0.61 |
| **Embedding** | 0.083 | 0.786 | 0.150 | 0.30 |
| **Agreement** | 0.760 | 0.452 | 0.567 | Both optimal |

**Key Findings**:
- Heuristic method achieves best F1 (0.630) with balanced precision and recall
- Embedding method has high recall (0.786) but low precision (0.083) at optimal threshold
- Agreement method improves precision slightly but reduces recall, resulting in lower F1 than heuristic alone

### Threshold Analysis

**Heuristic**: F1 peaks at 0.622 with threshold 0.61, providing good balance.

**Embedding**: F1 peaks at 0.150 with threshold 0.30, but precision never exceeds 0.083, indicating poor separation between aligned and misaligned PRs.

## Root Cause Analysis

### Why Embedding Method Performed Poorly

**Domain Mismatch**: Qwen3-Embedding-0.6B is trained on general text, not code-specific patterns. It achieves perfect recall but very low precision, flagging many false positives.

**Semantic vs. Factual Consistency**: Embeddings measure semantic similarity, not factual consistency. A PR message can be semantically similar to a patch description while making false claims (e.g., "updated tests" when no test files changed).

**Abstraction Level**: Using high-level patch representations may mask concrete inconsistencies that would be visible in raw code changes.

**Threshold Issues**: Even at optimal threshold (0.30), precision remains very low (0.083), suggesting the similarity distribution doesn't separate aligned and misaligned PRs well.

### Why Heuristic Method Performed Better

**Concrete Signals**: File-type consistency (40% weight) directly checks factual claims—either test files were changed or they weren't. This is objective and verifiable.

**Task-Specific Logic**: Accounts for task type differences (refactors can be brief, features should be detailed for large changes).

**Interpretability**: Each component has clear meaning, enabling debugging and refinement.

**Domain-Appropriate**: Designed specifically for PR-MCI detection with domain knowledge about how PR descriptions relate to code changes.

### Why Agreement Method Underperformed

**Too Conservative**: Requiring both methods to agree reduces recall (0.548 → 0.452) with only modest precision gain (0.742 → 0.760), resulting in lower F1 (0.630 → 0.567).

**Embedding Noise**: The embedding method's low precision contaminates the agreement method, as false positives are still included when both methods agree.

## Conclusion

1. Qwen3-Embedding-0.6B was justified by leaderboard performance and efficiency but underperformed for PR-MCI detection (F1 = 0.150)
2. Heuristic method achieved best performance (F1 = 0.630) through concrete, verifiable signals
3. Agreement method reduced performance (F1 = 0.567) due to embedding contamination

The heuristic method is used as the primary approach because:
- Highest F1-score (0.630) on validation set
- Interpretable components enable debugging
- Domain-appropriate design for PR-MCI detection
- Fast computation without model loading
- Consistent performance across threshold values

Key lessons: (1) semantic similarity does not equal factual consistency, (2) domain-specific design matters for concrete verification tasks, (3) leaderboard performance does not guarantee task performance, and (4) conservative approaches can backfire when one method introduces significant noise.
