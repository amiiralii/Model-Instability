"""Sum agreement counts across datasets (input CSVs contain TAAM percentages)."""
import csv
import math
import sys
from pathlib import Path

root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(root))
from tools.ezr import csv as dataset_rows

input_directory = root / "RQ2/results-agreement"
output_directory = input_directory / "aggregates"
all_sigmas = [0.15, 0.25, 0.35, 0.45, 0.55, 0.65, 0.75, 0.85, 1.00]
totals = {setting: [0] * len(all_sigmas) for setting in ["init", "rfn"]}
total_cases = 0

# Match each result to its dataset to recover the actual held-out size.
datasets = sorted((root / "data/optimize").glob("*/*.csv"))
if len(datasets) != 127 or len({path.name for path in datasets}) != 127:
    raise ValueError("Expected 127 datasets with unique filenames")

for dataset in datasets:
    n_rows = sum(1 for _ in dataset_rows(str(dataset))) - 1
    tests_size = min(100, n_rows // 2, n_rows - 52)  # Same rule as agreement.py.
    if tests_size < 1:
        raise ValueError(f"Dataset too small: {dataset.name}")
    with (input_directory / dataset.name).open(newline="") as source:
        rows = list(csv.reader(source))
    if (len(rows) != 3 or rows[0][0] != "setting"
            or [float(value) for value in rows[0][1:]] != all_sigmas
            or [row[0] for row in rows[1:]] != ["init", "rfn"]):
        raise ValueError(f"Unexpected CSV format: {dataset.name}")
    for row in rows[1:]:
        if len(row) != len(all_sigmas) + 1:
            raise ValueError(f"Wrong number of thresholds: {dataset.name}")
        for i, value in enumerate(row[1:]):
            percentage = float(value)
            if not math.isfinite(percentage) or not 0 <= percentage <= 100:
                raise ValueError(f"Invalid TAAM percentage: {dataset.name}")
            count = percentage * tests_size / 100
            # Only remove floating-point noise, not genuinely fractional counts.
            if not math.isclose(count, round(count), rel_tol=0, abs_tol=1e-8):
                raise ValueError(f"TAAM does not match held-out size: {dataset.name}")
            totals[row[0]][i] += round(count)
    total_cases += tests_size

output_directory.mkdir(parents=True, exist_ok=True)
output_file = output_directory / "aggregated.csv"
with output_file.open("w", newline="") as output:
    result = csv.writer(output)
    result.writerow(["setting", *all_sigmas])
    for setting in ["init", "rfn"]:
        result.writerow([setting, *totals[setting]])

# Keep the requested CSV shape; record its denominator separately.
(output_directory / "README.txt").write_text(
    f"aggregated.csv contains agreement counts summed over {len(datasets)} datasets.\n"
    f"Each count is out of {total_cases} actual held-out cases, not 12700.\n"
    "Small datasets use fewer than 100 held-out cases, as defined in agreement.py.\n"
)
print(f"Saved {output_file}")
print(f"{len(datasets)} datasets; each count is out of {total_cases} held-out cases.")
