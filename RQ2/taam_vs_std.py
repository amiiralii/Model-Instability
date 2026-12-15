"""Plot existing refined recommendation SD and TAAM at alpha=0.35; no new fits."""
import csv
import math
import os
from pathlib import Path

os.environ.setdefault("MPLCONFIGDIR", "/tmp/model-instability-matplotlib")
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

root = Path(__file__).resolve().parent.parent
recommendation_directory = root / "RQ1/results"
agreement_directory = root / "RQ1/results-agreement"
output_directory = root / "RQ2/results/taam-vs-std"
figure_directory = root / "docs/figures/results"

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

plt.rcParams.update({"font.family": "serif", "font.size": 12, "svg.fonttype": "none"})
fig, (top, bottom) = plt.subplots(2, 1, figsize=(26, 7.8), sharex=True,
                                gridspec_kw={"hspace": 0.13})
x = list(range(len(results)))
blue, orange = "#2878b5", "#d95f02"
top.plot(x, [row[1] for row in results], color=blue, marker="o", markersize=3,
         linewidth=1.6)
top.set_ylabel("Recommendation SD\n(win-score units)", fontsize=12)
top.set_ylim(bottom=0)
top.text(0.012, 0.90, "(a) Refined recommendation variability", transform=top.transAxes,
         fontsize=14, color=blue)
bottom.plot(x, [row[2] for row in results], color=orange, marker="o", markersize=3,
            linewidth=0.85)
bottom.set_ylabel("TAAM (%)\n$\\alpha=0.35$", fontsize=12)
bottom.set_ylim(-3, 105)
bottom.text(0.012, 0.90, "(b) Refined prediction agreement", transform=bottom.transAxes,
            fontsize=14, color=orange, bbox=dict(facecolor="white", edgecolor="none", alpha=0.8))
bottom.set_yticks([0, 25, 50, 75, 100])
bottom.set_xticks(x, [row[0] for row in results], rotation=90, fontsize=6.5)
bottom.set_xlabel("127 datasets ordered by increasing refined recommendation standard deviation",
                  fontsize=13, labelpad=10)
for ax in (top, bottom):
    ax.set_xlim(-1, len(results))
    ax.grid(axis="y", alpha=0.22)
    ax.spines[["top", "right"]].set_visible(False)
    ax.tick_params(axis="x", length=2)
fig.subplots_adjust(left=0.047, right=0.995, top=0.98, bottom=0.33)
figure_directory.mkdir(parents=True, exist_ok=True)
for extension in ("png", "svg"):
    fig.savefig(figure_directory / f"refined_taam_vs_std.{extension}", dpi=220)
plt.close(fig)

(output_directory / "caption.txt").write_text(
    "Refined recommendation variability and prediction agreement across 127 datasets. "
    "The upper panel shows recommendation standard deviation in the existing win-score "
    "units; the lower panel shows TAAM at alpha=0.35. Both panels use the same dataset "
    "order, sorted by increasing recommendation standard deviation (alphabetical ties). "
    "Lower SD and higher TAAM indicate greater stability. Values come from the separate "
    "recommendation and prediction-agreement experiments; no additional model runs, "
    "normalization, smoothing, or statistical tests are used. Connecting lines guide "
    "the eye across discrete datasets. TAAM percentages use each dataset's actual "
    "held-out size.\n"
)
print(f"Matched and plotted {len(results)} datasets")
print(f"Figure: {figure_directory / 'refined_taam_vs_std.png'}")
