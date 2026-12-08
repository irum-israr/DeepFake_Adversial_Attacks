# Source archive and provenance

This public-facing repository contains only **curated aggregate outputs** and figures reconstructed from them. It deliberately excludes raw face images and the large development archives.

Primary source artifacts used in the underlying evaluation and earlier audits (not republished here):

- `Five_XAI_All_19200_Cases.csv`: final 19,200 CLIP attack cases for five XAI methods.
- `GenD_3XAI_Binary_11520.csv`: final 11,520 GenD attack cases for three XAI methods.
- `GenD_3XAI_Flip_Rates.csv`: model-specific flip summaries, checked against raw flags.
- `GenD_REPAIRED_AND_AUDITED.zip`: corrected GenD identifiers/labels and aggregate accuracy/ASR tables.
- `GenD_Faithfulness_CLIPaligned_v2_LATEST.zip`: 720 deletion/insertion curves and 2,160 target-score records.
- `DF40_shared_240.zip` and `manifest.csv`: shared 240-image evaluation subset and archive metadata.
- `CLIP_SLIC_240_reference.zip`: SLIC segmentation references used in earlier checks.
- `COMPARISON_RESULTS-20261207T232912Z-1-001.zip`: paired research comparisons.

Not all raw heatmap/checkpoint ZIP uploads passed complete archive integrity checks. Accordingly, this repo does not assert that original detector weights and inference code can be reconstructed from these aggregate results alone.

Stored summary CSVs were selected from audited analysis exports and checked using `scripts/verify_outputs.py`. SHA-256 hashes of the files in this public package can be obtained with ordinary `sha256sum`, but that does not establish provenance of the omitted raw training/inference artifacts.
