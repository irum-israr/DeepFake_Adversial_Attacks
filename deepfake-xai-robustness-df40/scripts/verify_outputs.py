#!/usr/bin/env python3
"""Check consistency of the included audited SUMMARY exports.

This does NOT reproduce the detector, attribution heatmaps or attacks.
Run with: python scripts/verify_outputs.py
"""
from pathlib import Path
import csv
import math

ROOT = Path(__file__).resolve().parents[1]
TABLES = ROOT / "results" / "tables"

def rows(filename):
    path = TABLES / filename
    assert path.is_file(), f"Missing {path}"
    with path.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def near(value, expected, tol=0.0005):
    assert math.isclose(float(value), expected, abs_tol=tol), (value, expected)

methods = rows("clean_accuracy_by_generator.csv")
assert len(methods) == 8
assert {s["DF40_method"] for s in methods} == {
    "CollabDiff","DeepFaceLab","HeyGen","MidJourney6",
    "StarGAN","StarGANv2","StyleCLIP","WhichFaceIsReal"
}
assert all(int(s["n"]) == 30 for s in methods)
assert sum(int(s["n"]) for s in methods) == 240

gend_correct = sum(int(s["n"]) * float(s["GenD_clean_accuracy"]) for s in methods)
clip_correct = sum(int(s["n"]) * float(s["CLIP_clean_accuracy"]) for s in methods)
near(gend_correct, 187)
near(clip_correct, 150)

overall = rows("all_image_attack_summary_by_XAI.csv")
assert len(overall) == 8
for entry in overall:
    assert int(entry["n_cases"]) == 3840
    n = int(entry["initially_correct_cases"])
    succ = int(entry["successful_attacks"])
    near(float(entry["conditional_ASR_pct"]), 100 * succ / n)
assert sum(int(x["n_cases"]) for x in overall if x["model"] == "GenD") == 11520
assert sum(int(x["n_cases"]) for x in overall if x["model"] == "CLIP") == 19200

p_xai = rows("paired_ASR_by_XAI.csv")
assert len(p_xai) == 3
assert {x["XAI"] for x in p_xai} == {"LIME", "RISE", "LeGrad"}
for row in p_xai:
    assert int(row["joint_images"]) == 118
    near(row["Difference_pp"],float(row["GenD_ASR_pct"])-float(row["CLIP_ASR_pct"]))
    assert float(row["CI95_low_pp"]) <= float(row["Difference_pp"]) <= float(row["CI95_high_pp"])

setting_tests = rows("paired_48_setting_McNemar_Holm.csv")
assert len(setting_tests) == 48
assert all(int(row["n_images"]) == 118 for row in setting_tests)
assert sum(row["Significant_05"].strip().lower() == "true" for row in setting_tests) == 7

for table in ("paired_ASR_by_attack.csv","paired_ASR_by_region.csv",
              "paired_FGSM_ASR_by_class.csv"):
    assert rows(table)
assert len(rows("paired_FGSM_ASR_by_class.csv")) == 2

faith = rows("GenD_fake_class_faithfulness_AUC.csv")
assert len(faith) == 3
for x in faith:
    d = float(x["Random_Deletion_AUC"])-float(x["Deletion_AUC"])
    i = float(x["Insertion_AUC"])-float(x["Random_Insertion_AUC"])
    near(x["Combined_Advantage"],(d+i)/2,1e-9)

assert (ROOT/"workflow"/"methodology_pipeline.svg").is_file()
assert (ROOT/"workflow"/"methodology_pipeline.png").is_file()
print("PASS: 240 matched images across eight methods (187 GenD and 150 CLIP clean-correct).")
print("PASS: 11,520 GenD + 19,200 CLIP attack cases.")
print("PASS: 118-image paired XAI summaries; 48 setting tests (7 Holm-significant).")
print("PASS: 3 GenD deletion/insertion faithfulness summaries, arithmetic checked.")
print("This verifies stored summary outputs, NOT original model checkpoints or attack generation.")
