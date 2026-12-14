# Data integrity and scope of checks — December 2026

The executed Colab notebook reports 11,607 training, 2,901 validation, and 3,639 test **rows** (18,147 total). Checkpoint 2 split manifests are fetched from GitHub commit `7ed7b2003c59e18f31146a248247850bda0b71fb` and validated against pinned Git blob checksums, counts, image SHA-256, and class mapping before training. The downloaded dataset revision is `9e97599868962bd0079b8db4b7f1efa9185fa1e7` of `mohanty/PlantVillage`. Frozen CSVs remain upstream; exact download steps are in README.

## Observed
- Exact SHA-256 overlap across the three partitions: **zero**, as asserted and logged by the notebook.
- One repeated SHA-256 occurs **inside** the held-out test split: 3,638 unique hashes among 3,639 rows. This was **not** silently removed.
- pHash distance <= 4 generated **30 potential cross-split pairs**: **8 train/val, 17 train/test, 5 val/test**. **One pair has different class labels.** pHash similarity is a **screening heuristic**, not proof that photos depict the same physical leaf.
- **22 distinct test paths** appear in those flagged pairs. All 22 are classified correctly in clean test across all six runs. A post-hoc descriptive check after excluding flagged test paths (3,617 rows) is in `posthoc_near_duplicate_sensitivity.csv`. This is NOT a new uncontaminated test or a resolution of the original split. It cannot establish independence of biological leaves or exclude other close duplicates.
- Human side-by-side inspection of candidate pairs against original full-resolution images was **not performed** in this package (the raw dataset was not provided). Do not claim this review passed.
- The source manifest does not demonstrate verified physical leaf ID independence. A fully leaf-disjoint re-split and retraining are **not claimed**.

## Interpretive boundary
The three-seed results demonstrate a repeated advantage of brightness augmentation on synthetic brightness transforms under this frozen split. They do **not** demonstrate real-field disease diagnosis performance, eliminate near-duplicate risks, or establish statistical significance. See original `results/near_duplicates_review.csv` for each flagged pair and `results/test_predictions_with_ids.csv` for auditable sample-level predictions.
