# Methodology: how we reached the comparison

![Experiment pipeline](../workflow/methodology_pipeline.svg)

## Stage 1: Choose the test images

We used **240 matched evaluation images** from eight unknown-method groups in DF40:

`CollabDiff`, `DeepFaceLab`, `HeyGen`, `MidJourney6`, `StarGAN`, `StarGANv2`, `StyleCLIP` and `WhichFaceIsReal`.

Each group has **15 real and 15 fake images**. The excluded `e4e` group has public reports of incomplete or problematic archives in the DF40 issue tracker. This is a narrower evaluation set than the full DF40 benchmark.

## Stage 2: Get a normal prediction

On every image, we asked two detectors to predict **real or fake**:
- **CLIP ViT-L/14 baseline**, using a linear classifier.
- **GenD**, a CLIP-related detector adapted with a different training strategy.

We recorded the clean prediction and compared it with the true label before attacking anything.

## Stage 3: Explain what the model paid attention to

We used five explanation methods for CLIP (LIME, RISE, GradCAM++, GradSAM and LeGrad) and three for GenD (LIME, RISE and LeGrad). Each heatmap assigns importance across the image.

We grouped pixels into SLIC superpixels, averaged heatmap scores per segment, and selected four rankings: Top-1, Top-2, Top-3 and Flop-1. **Top-3 means three highly ranked segments, not three separate tests on three whole images.** The model-specific heatmap can select different pixels for GenD and CLIP.

## Stage 4: Test whether a small targeted change fools the detector

For each model, explanation method, and selected region, we applied:
- FGSM (nominal epsilon 0.01), one step.
- I-FGSM, PGD and GNP (nominal epsilon 0.30), iterative attacks.

We then reclassified the adversarial image and recorded whether the prediction changed or a previously correct decision became incorrect. These two events are **not always the same**.

The epsilon choices follow the reference attack setup in Cirillo et al. (2025); their very different budgets mean comparisons **across attack families** do not measure equal-strength attacks. GenD LIME's original attack hyperparameter fields were not stored, so exact equivalence of its parameters is unverified.

## Stage 5: Store final summaries

The number of attack cases is:

```
CLIP: 240 images × 5 XAI × 4 attacks × 4 regions = 19,200 cases
GenD: 240 images × 3 XAI × 4 attacks × 4 regions = 11,520 cases
```

The summary CSVs in `results/tables/` contain clean accuracy, adversarial accuracy, flip rates, conditional ASR, and grouped comparisons.

## Stage 6: Pair the same images

Both detectors classified **118 of the 240 images** correctly before attack:
- 86 were real.
- 32 were fake.

We matched their case records by image, common XAI method, attack and region. This produces **118 × 3 × 4 × 4 = 5,664 paired attack settings** for evaluating success, with 48 (3 × 4 × 4) distinct setting-level tests. We used paired exact McNemar tests and Holm adjustment at the setting level, and image-wise bootstrap/permutation comparisons for XAI aggregates.

The reported 48 statistical comparisons are **not 48 independent experiments**. They share images and settings.

## Stage 7: Additional GenD faithfulness analysis

For 240 images and 3 GenD explanation methods we saved **720 ranked deletion/insertion curves** and assessed model output against random masking curves. Three target-score views were archived per XAI, producing 2,160 target-specific summaries.

This is **not** the same as the segment-level Pearson faithfulness calculation from Cirillo et al.; no matched CLIP deletion/insertion study is included.

## Research questions, answered only as far as the data allows

- **Within-model XAI:** The choice of explanation method changes ASR, especially under FGSM. Strong attacks largely saturate, and small percentage differences may not be practically meaningful.
- **GenD vs CLIP:** GenD has better overall clean accuracy but is more vulnerable to pooled FGSM under the matched joint-correct subset. The direction reverses between real and fake subsets.
- **Does GenD's generalization mechanism cause vulnerability?** The outcome motivates that question but does **not** prove it. There is no architecture-isolating ablation, and the two detection pipelines differ in training and classification.
