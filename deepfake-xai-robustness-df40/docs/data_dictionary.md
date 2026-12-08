# Reading the output CSVs

| Column / quantity | Meaning |
|---|---|
| `clean_accuracy_pct` | Correct predictions on original images / all evaluated original images × 100 |
| `adversarial_accuracy_pct` | Correct predictions after perturbation / all attacked cases × 100 |
| `accuracy_drop_pp` | Clean minus attacked accuracy, in **percentage points** |
| `flip_rate_pct` | Model prediction changed in either direction; initially incorrect cases may improve |
| `conditional_ASR_pct` | Among originally correct cases, fraction made incorrect by the attack × 100 |
| `GenD_ASR_pct`, `CLIP_ASR_pct` | Model-specific conditional ASRs in a joint-correct image subset |
| `Difference_pp` | GenD ASR minus CLIP ASR in percentage points, not a relative percent change |
| `McNemar_p` | Exact paired disagreement test on binary success per matched image for a specific attack/region/XAI |
| `Holm_p` | Family-wise multiple-comparisons adjustment for the tested settings |
| `Deletion_AUC` | Average fake-class output along deletion of top-ranked regions |
| `Insertion_AUC` | Average fake-class output along progressive insertion of top-ranked regions |
| `Combined_Advantage` | 0.5 × [(Random deletion AUC − ranked deletion AUC) + (ranked insertion AUC − random insertion AUC)] |

**Different populations:**
- `all_image_attack_summary_by_XAI.csv` covers 240 images per detector, but each detector has a different originally correct subset for conditional ASR.
- `paired_ASR_by_XAI.csv`, `paired_ASR_by_attack.csv`, `paired_ASR_by_region.csv`, `paired_FGSM_ASR_by_class.csv`, and `paired_48_setting_McNemar_Holm.csv` use the **118 images that both models got right initially**.
- `GenD_fake_class_faithfulness_AUC.csv` uses GenD's 240-image auxiliary faithfulness analysis.

Each model's case-level dataset included **4 region selections × 4 attacks per method**. These 16 cases per image are correlated; do not treat them as independent people or independent images. The primary aggregate confidence intervals resampled at the **image level**.
