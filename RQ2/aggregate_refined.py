"""Export refined TAAM (%) at 0.35 and recommendation SD for each dataset."""
import csv
from pathlib import Path

root = Path(__file__).resolve().parent.parent
agreement_directory = root / "RQ1/results-agreement"
std_directory = root / "RQ1/results"
output_file = root / "RQ2/results/refined_agreement_std.csv"

agreement_files = {path.stem: path for path in agreement_directory.glob("*.csv")}
std_files = {path.stem: path for path in std_directory.glob("*.csv")}
if not agreement_files or agreement_files.keys() != std_files.keys():
    raise ValueError("Agreement and STD results must contain the same datasets")

results = []
for dataset in sorted(agreement_files):
    with agreement_files[dataset].open(newline="") as source:
        settings = {row["setting"].strip(): row for row in csv.DictReader(source)}
        agreement = float(settings["rfn"]["0.35"])

    with std_files[dataset].open(newline="") as source:
        metrics = {row[0].strip(): row[1].strip() for row in csv.reader(source) if row}
        std = float(metrics["Recom Sugg. Std"])

    results.append([dataset, agreement, std])

output_file.parent.mkdir(parents=True, exist_ok=True)
with output_file.open("w", newline="") as output:
    writer = csv.writer(output)
    writer.writerow(["Dataset", "agreement on 0.35 threshold", "std"])
    writer.writerows(results)

print(f"Saved {len(results)} datasets to {output_file}")
