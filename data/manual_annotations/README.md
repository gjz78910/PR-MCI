# Manual Annotation Data

This directory contains 974 manually annotated PRs from the AIDev dataset.

## Structure

- `*.md` - 974 individual annotation markdown files (one per PR)
- `../manual_annotations_validation.csv` - Consolidated validation annotations (600 PRs)
- `../manual_annotations_rq2_taxonomy.csv` - RQ2 taxonomy classifications (432 PRs)

## Annotation Format

Each `.md` file contains:
- **PR metadata**: ID, agent, task type, title, body
- **Annotator 1 labels**: alignment label, confidence, notes
- **Annotator 2 labels**: alignment label, confidence, notes  
- **Consensus**: final label and notes (for disagreements)
- **Taxonomy** (if applicable): failure type and evidence

## Alignment Labels

- `aligned`: Description matches code changes
- `partial`: Description partially matches (omits some changes)
- `misaligned`: Description does not match code changes

## Usage

- **Validation set**: Use `manual_annotations_validation.csv` for method validation
- **Taxonomy analysis**: Use `manual_annotations_rq2_taxonomy.csv` for RQ2
- **Raw files**: Use individual `.md` files for detailed annotation notes
