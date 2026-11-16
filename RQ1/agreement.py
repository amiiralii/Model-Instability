import sys
from pathlib import Path
from csv import writer

sys.path.append(str(Path(__file__).resolve().parent.parent))
from tools.ezr import *

file_directory = sys.argv[1] if len(sys.argv) > 1 else "data/optimize/misc/auto93.csv"
repeats = 20
all_sigmas = [0.15, 0.25, 0.35, 0.45, 0.55, 0.65, 0.75, 0.85, 1.00]

all_data = Data(csv(file_directory))
# One evaluation scale for all models and the original dataset's reference SD.
ys = {id(row): disty(all_data, row) for row in all_data.rows}
b4 = adds(ys.values())

# Keep the same held-out cases across both configurations and all runs.
rows = all_data.rows[:]
random.Random(2026).shuffle(rows)
# Leave 52 training candidates: likely() leaves two rows unqueried.
tests_size = min(100, len(rows) // 2, len(rows) - 52)
if tests_size < 1:
    raise ValueError("Need at least 53 rows for a holdout and the 50-label budget")
test = clone(all_data, rows[:tests_size])
train = clone(all_data, rows[tests_size:])

agreements = {}
for setting, budget, acq, leaf, impurity in [
    ("init", 20, "xploit", 2, "entropy"),
    ("rfn", 50, "near", 3, "gini"),]:
    the.Budget = budget
    the.acq = acq
    the.leaf = leaf
    the.Impurity = impurity
    trees = []
    for rand_seed in range(repeats):
        the.seed = rand_seed
        random.seed(the.seed)
        labels = likely(train)
        tree = Tree(clone(train, labels))
        # After fitting, express each node's mean on the common d2h scale.
        # Only acquired training rows contribute; tree splits stay unchanged.
        for _, node in treeNodes(tree):
            node.mu = sum(ys[id(row)] for row in node.rows) / len(node.rows)
        trees.append(tree)

    counts = {sigma: 0 for sigma in all_sigmas}
    for row in test.rows:
        preds = adds(treeLeaf(tree, row).mu for tree in trees)
        for sigma in all_sigmas:
            if preds.sd < sigma * b4.sd:
                counts[sigma] += 1
    agreements[setting] = [100 * counts[sigma] / tests_size for sigma in all_sigmas]

output_directory = Path(__file__).resolve().parent / "results-agreement"
output_directory.mkdir(parents=True, exist_ok=True)
output_file = output_directory / Path(file_directory).name
with output_file.open("w", newline="") as output:
    result = writer(output)
    result.writerow(["setting", *all_sigmas])
    result.writerow(["init", *agreements["init"]])
    result.writerow(["rfn", *agreements["rfn"]])
print(f"Saved {output_file}")
