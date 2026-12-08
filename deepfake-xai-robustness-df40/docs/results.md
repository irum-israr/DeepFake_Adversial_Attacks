# Results from archived final outputs

These results were derived from the **240-image matched DF40 subset**. They must not be mixed with an older **231-image CLIP-only partial analysis**.

## 1. Clean prediction performance

![Clean accuracy](../figures/clean_accuracy_by_class.svg)

| Group | n | GenD accuracy | CLIP accuracy |
|---|---:|---:|---:|
| Overall | 240 | **77.92% (187 correct)** | 62.50% (150 correct) |
| Real | 120 | 71.67% (86 correct) | **95.83% (115 correct)** |
| Fake | 120 | **84.17% (101 correct)** | 29.17% (35 correct) |

On 240 images, both detectors were correct on 118, GenD alone on 69, CLIP alone on 32, and neither on 21. Clean-performance paired McNemar exact p = **0.000296**. The subset contains **118 jointly correct images: 86 real and 32 fake**.

The overall accuracy result masks a very different real/fake error profile. A higher pooled accuracy should not be interpreted as a uniformly better detector across both classes.

## 2. Paired adversarial comparison

![ASR by attack](../figures/paired_ASR_by_attack.svg)

**Denominator:** The 118 images initially correctly classified by both models. Each attack result below pools the three common XAI methods and four region settings.

| Attack | GenD conditional ASR | CLIP conditional ASR |
|---|---:|---:|
| FGSM | **34.04%** | 12.08% |
| I-FGSM | 98.23% | 99.65% |
| PGD | 99.22% | 100.00% |
| GNP | 98.80% | 99.65% |

Near-total success of strong iterative attacks indicates **saturation** at the archived large epsilon. This prevents careful ranking of detector robustness under those conditions.

![ASR by common XAI](../figures/paired_ASR_by_XAI.svg)

| XAI | GenD ASR | CLIP ASR | GenD − CLIP (pp) | Image-wise 95% CI (pp) | Holm-adjusted p |
|---|---:|---:|---:|---|---:|
| LIME | 85.01% | 78.76% | +6.25 | +3.81 to +8.63 | 0.000150 |
| RISE | 80.14% | 77.33% | +2.81 | +0.64 to +4.98 | 0.016749 |
| LeGrad | 82.57% | 77.44% | +5.14 | +3.07 to +7.20 | 0.000150 |

All three XAI aggregate differences are statistically significant according to the archived image-wise paired-permutation analysis with Holm correction. These pooled results do not imply that *every* attack/region setting differs.

**48 setting-level paired exact McNemar tests were evaluated; only 7 remained significant after Holm correction.** All seven were FGSM attacks on top-ranked regions (LIME Top-1/2/3; LeGrad Top-1/2/3; RISE Top-2).

## 3. The real/fake reversal under FGSM

![FGSM by class](../figures/FGSM_ASR_by_class.svg)

| Matched clean-correct true class | Images | GenD FGSM ASR | CLIP FGSM ASR |
|---|---:|---:|---:|
| Real | 86 | **44.67%** | 8.53% |
| Fake | 32 | 5.47% | **21.61%** |

The pooled FGSM result is substantially influenced by the fact that more *real* images than *fake* images were jointly correct. This observed reversal is an important result; it should be replicated on a larger class-balanced matched set before drawing a broad generalization.

## 4. Within-model XAI outcomes

Across all 240 images (but each model uses its **own initially-correct denominator**), the descriptive conditional ASR estimates are:

| Model | LIME | RISE | LeGrad | GradCAM++ | GradSAM |
|---|---:|---:|---:|---:|---:|
| GenD | 82.99% | 78.58% | 80.18% | n/a | n/a |
| CLIP | 78.71% | 77.54% | 77.63% | 78.04% | 78.88% |

**Do not read these across-model descriptive figures as paired evidence.** For a detector-to-detector inference use the joint-correct 118-image results above.

GradSAM's CLIP overall ASR is the highest among five XAI methods, but the difference to LIME is only **0.17 percentage points** and does not establish practical dominance. The overall XAI averages include nearly saturated iterative attacks. The [original method-wise paired tests](../results/tables/within_model_XAI_paired_tests.csv) give the detailed uncertainty.

## 5. GenD-only explanation faithfulness

![GenD faithfulness](../figures/GenD_fake_class_faithfulness.svg)

| XAI | Deletion AUC | Insertion AUC | Combined random-adjusted advantage |
|---|---:|---:|---:|
| LIME | 0.8551 | 0.9010 | **+0.0226** |
| RISE | 0.8662 | 0.8718 | +0.0024 |
| LeGrad | 0.8362 | 0.8367 | −0.0001 |

Higher insertion AUC and lower deletion AUC are favorable under the saved protocol. The combined advantage is the average of the deletion and insertion improvements relative to a random-masking control.

**Caution:** The masking protocol altered GenD fake-class probabilities substantially even for real images. These data are not the original baseline paper's segment-level Pearson correlation. Matched CLIP deletion/insertion evaluation is not archived.

## Data sources for every number

See the nine CSV summaries in [`results/tables/`](../results/tables/), derived from the archived model-specific case-level output CSVs. Use [`scripts/verify_outputs.py`](../scripts/verify_outputs.py) to check core record counts, summary arithmetic, eight methods, and the 48 paired tests.
