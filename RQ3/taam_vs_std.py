"""Plot existing refined recommendation SD and TAAM at alpha=0.35; no new fits."""
import csv
import math
import os
from pathlib import Path

os.environ.setdefault("MPLCONFIGDIR", "/tmp/model-instability-matplotlib")
import matplotlib
matplotlib.use("Agg")
matplotlib.rcParams["svg.hashsalt"] = "ezr"
import matplotlib.pyplot as plt

root = Path(__file__).resolve().parent.parent
recommendation_directory = root / "RQ2/results"
agreement_directory = root / "RQ2/results-agreement"
output_directory = root / "RQ3/results/taam-vs-std"
figure_directory = output_directory

recommendation_files = {p.stem: p for p in recommendation_directory.glob("*.csv")}
agreement_files = {p.stem: p for p in agreement_directory.glob("*.csv")}
if set(recommendation_files) != set(agreement_files) or len(agreement_files) != 127:
    raise ValueError("Expected matching recommendation and TAAM results for all 127 datasets")

results = []
for dataset, path in recommendation_files.items():
    with path.open(newline="") as source:
        metrics = {row[0].strip(): row[1].strip() for row in csv.reader(source) if row}
    with agreement_files[dataset].open(newline="") as source:
        reader = csv.DictReader(source)
        threshold = next(key for key in reader.fieldnames[1:] if float(key) == 0.35)
        settings = {row["setting"].strip(): row for row in reader}
    std = float(metrics["Recom Sugg. Std"])
    taam = float(settings["rfn"][threshold])
    if not math.isfinite(std) or std < 0 or not math.isfinite(taam) or not 0 <= taam <= 100:
        raise ValueError(f"Invalid values for {dataset}")
    results.append((dataset, std, taam))

# Alphabetical order resolves equal SD values without using TAAM to order ties.
results.sort(key=lambda row: (row[1], row[0]))
output_directory.mkdir(parents=True, exist_ok=True)
with (output_directory / "refined_taam_vs_std.csv").open("w", newline="") as output:
    writer = csv.writer(output)
    writer.writerow(["dataset", "refined_recommendation_std", "refined_taam_0.35"])
    writer.writerows(results)

fig, ax = plt.subplots(figsize=(8, 4.2), layout="constrained")
ax.scatter([r[2] for r in results], [r[1] for r in results],
           color="#286ab8", alpha=0.68, s=19, edgecolors="none")
ax.set(xlim=(-1, 101), ylim=(-1, max(55, max(r[1] for r in results) + 2)),
       xlabel="TAAM at α = 0.35 (%)", ylabel="Recommendation SD (win-score units)")
ax.set_axisbelow(True)
ax.grid(axis="y", color="#dfdfdf")
ax.spines[["top", "right"]].set_visible(False)
for extension in ("png", "svg"):
    fig.savefig(figure_directory / f"refined_taam_vs_std.{extension}", dpi=200,
                metadata={"Date": None} if extension == "svg" else None)
plt.close(fig)
svg = figure_directory / "refined_taam_vs_std.svg"
svg.write_text("\n".join(line.rstrip() for line in svg.read_text().splitlines()) + "\n")
(output_directory / "caption.txt").write_text(
    "Figure 10. Prediction agreement and recommendation variability under refined "
    "settings. Each point represents one of 127 datasets. Higher TAAM at alpha "
    "0.35 and lower recommendation SD indicate greater stability.\n"
)
print(f"Matched and plotted {len(results)} datasets")
