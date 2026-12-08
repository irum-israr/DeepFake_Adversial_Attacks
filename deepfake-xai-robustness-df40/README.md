# Explainability-guided adversarial robustness: GenD vs CLIP ViT-L/14

**A compact results repository for an academic experiment on eight DF40 unknown-method groups.**

**Authors:** Irum Israr, Laiba Rao, Fizza Raouf Khan  
**Study type:** Comparative evaluation of deepfake detectors; not a new detector or a defense method.  
**Evidence:** 240 matched real/fake images; 30,720 recorded attack evaluations.

![Our methodology in plain language](workflow/methodology_pipeline.png)

## At a glance

| Item | What was evaluated |
|---|---|
| Dataset | 8 DF40 unknown-method groups; 15 real + 15 fake images per group (240 total) |
| Models | CLIP ViT-L/14 with linear classifier; GenD |
| XAI, CLIP | LIME, RISE, GradCAM++, GradSAM, LeGrad |
| XAI, GenD | LIME, RISE, LeGrad |
| Image regions | SLIC-based Top-1, Top-2, Top-3, Flop-1 |
| Attacks | FGSM, I-FGSM, PGD, GNP |
| Attack records | CLIP: 19,200; GenD: 11,520 |
| Fair paired ASR subset | 118 images initially classified correctly by **both** models |

### Main results

| Outcome | GenD | CLIP ViT-L/14 |
|---|---:|---:|
| Clean accuracy (all 240 images) | **77.92%** | **62.50%** |
| Clean real-image accuracy (120 real) | 71.67% | **95.83%** |
| Clean fake-image accuracy (120 fake) | **84.17%** | 29.17% |
| Conditional FGSM ASR (118 jointly correct, pooled over common XAI methods and regions) | 34.04% | **12.08%** |

A **lower ASR means stronger robustness**. GenD has higher overall clean accuracy, but higher FGSM attack success on the jointly correct subset. That is *not* evidence that LayerNorm tuning alone caused the difference.

See [results and comparisons](docs/results.md) for confidence intervals, per-XAI, per-region and class-wise results.

## What we did, in simple words

1. We selected 240 images from eight DF40 unknown-method groups. Every group contributed 15 real and 15 fake images. We left out **e4e** because of reported dataset availability and completeness issues.
2. We evaluated **both models on the same images** and recorded their clean predictions.
3. We generated explanation heatmaps showing which image areas influenced each model. CLIP had five XAI methods; GenD had three.
4. SLIC divided each image into segments. From each model-specific heatmap, we selected the most relevant **Top-1/2/3** regions and the least relevant **Flop-1** region.
5. We applied four gradient-based attacks **only inside those selected regions** and ran the detector again.
6. We measured clean and attacked accuracy, prediction flips, accuracy drops and conditional attack success.
7. We paired cases by **image ID + XAI + attack + region**. To compare attack success fairly, we restricted the primary paired ASR analysis to **118 images both detectors classified correctly before attack**.
8. Separately, we evaluated GenD's explanation faithfulness using deletion/insertion curves versus random masking.

The [methodology diagram](workflow/methodology_pipeline.svg) and [editable Mermaid flowchart](workflow/methodology.mmd) show the whole workflow. See [step-by-step methodology](docs/methodology.md) for an approachable explanation of each stage.

## Outputs in this repository

- `workflow/` — simple methodology figure in SVG/PNG plus editable Mermaid source.
- `figures/` — five legible, independently re-plotted result figures (SVG + PNG).
- `results/tables/` — **nine final aggregate tables**. These are analysis outputs, not per-image datasets.
- `docs/` — methodology, exact metric definitions, main findings, limitations, and source references.
- `scripts/verify_outputs.py` — checks the summary files and expected counts without a GPU.

Run the simple verification script:

```bash
python scripts/verify_outputs.py
```

There are **no original face images, model weights, sensitive keys, temporary checkpoints, or older partial 231-image figures** here. Original source case-level CSVs remain in the research archive rather than this lean public package.

## Evidence boundaries

- **GenD faithfulness is not identical to the baseline paper's Pearson faithfulness.** The current stored results are deletion/insertion AUC and random-control advantages, without a matched CLIP faithfulness run.
- The GenD LIME attack rows were missing original attack hyperparameter metadata; parameters must not be invented.
- Strong iterative attacks are nearly saturated under their recorded high perturbation budget. This limits robustness ranking.
- The two models have different training and prediction pipelines; this cannot isolate the causal contribution of GenD's architectural changes.
- The 118 jointly correct images include 86 real and only 32 fake cases; therefore class-specific results matter.

Full [study limitations](docs/limitations.md) are documented here. **This repository reports archived experiments; it does not claim to rerun attacks, retrain models, or reproduce the exact published checkpoints.**

## Related sources

- Cirillo, Gervasio, Amerini, 2025, *Explainability-driven adversarial robustness assessment for generalized deepfake detectors*: https://doi.org/10.1186/s13635-025-00211-9
- Ojha, Li, Lee, 2023, *Towards Universal Fake Image Detectors That Generalize Across Generative Models*: https://doi.org/10.1109/CVPR52729.2023.02345
- Yermakov *et al.*, 2026, *Deepfake Detection That Generalizes Across Benchmarks*: https://doi.org/10.1109/WACV61042.2026.00082
- DF40 official repository: https://github.com/YZY-stack/DF40
- DF40 e4e archival/completeness reports: [#34](https://github.com/YZY-stack/DF40/issues/34), [#35](https://github.com/YZY-stack/DF40/issues/35), [#41](https://github.com/YZY-stack/DF40/issues/41)

**Status:** Research result repository. Includes documented limitations; not a claim that every originally proposed experiment or metric was completed.
