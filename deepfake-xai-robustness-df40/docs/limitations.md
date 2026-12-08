# Known limitations and boundaries of interpretation

The repository deliberately includes the **main audited outputs only**. Avoid treating a compact results package as a complete end-to-end reconstruction of every originally planned experiment.

1. **Original scope changed.** SAGNet could not be evaluated because the required pretrained weights were not available in the project workflow. The project did not run OpenFake, the full DF40 suite, or the older WILD benchmark proposed initially. Only eight selected unknown-method DF40 groups were evaluated.
2. **e4e exclusion.** Public DF40 issues [#34](https://github.com/YZY-stack/DF40/issues/34), [#35](https://github.com/YZY-stack/DF40/issues/35), and [#41](https://github.com/YZY-stack/DF40/issues/41) describe archive/extraction and completeness problems. We excluded e4e from this evaluation. Those public issues do not establish that every copy or download is defective.
3. **GenD LIME attack metadata.** 3,840 archived LIME cases lack original epsilon, alpha, step count, measured L-infinity perturbation, and attacked probabilities. The label and XAI method can be recovered, but missing attack settings cannot be inferred from other methods.
4. **Only three shared XAI methods.** CLIP evaluates five XAI methods; GenD evaluates three. Cross-model paired ASR comparisons involve **LIME, RISE and LeGrad only**.
5. **Different salient pixels are possible.** SLIC-style segmentation/ranking was applied to each model's explanations. Equal names such as `Top1` do not guarantee attacking the exact same pixels.
6. **The exact CLIP trained linear-head provenance is not fully reconstructable from the summary data.** The model is a CLIP ViT-L/14 linear-classifier baseline but should not be described as an exact reproduction of Cirillo et al.'s weights without separate checkpoint verification.
7. **High-budget saturation.** The stronger iterative attacks approach 100% ASR. The archived setup uses distinctly different nominal budgets (FGSM 0.01 vs iterative epsilon 0.30); don't compare them as if equal perturbation strength.
8. **Class-dependent outcomes.** The joint-correct 118-image subset includes **86 real and 32 fake**. On FGSM the model comparison reverses by class. The small fake subset makes broad claims fragile.
9. **GenD faithfulness is auxiliary.** Deletion/insertion AUC versus random masks is saved for GenD, not a matched cross-model faithfulness comparison. The original Cirillo Pearson segment correlation was not generated. Saved GenD metadata flags LIME heatmap attribution target as unverified.
10. **Masking out-of-distribution effects.** Archived random deletion curves caused a strong fake-class response on both true real and true fake images, potentially biasing deletion/insertion AUC interpretation.
11. **No causal test of GenD's mechanism.** Different training data, heads, and preprocessing confound a claim that GenD's LayerNorm-related generalization caused a particular attack vulnerability. The results describe model pipelines, not isolated architecture factors.
12. **Summary-only archive.** Full dataset images, private checkpoints, some large heatmap archives, original exact training notebooks and per-image attack CSVs are intentionally **not** uploaded here. This repo's script verifies stored aggregates; it does not regenerate adversarial examples.

**Do not claim:** Pearson faithfulness completed, all original datasets evaluated, GenD architecture causally responsible, or a complete white-box reproduction of published weights.
