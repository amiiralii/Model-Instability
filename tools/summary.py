"""Summarize the saved EZR comparisons without fitting models."""
import csv
from collections import Counter
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parents[1]


def records(folder):
    with (ROOT / folder / 'aggregates/aggregated.csv').open(newline='') as source:
        return list(csv.DictReader(source))


def main():
    baseline = records('RQ1/results')
    paired = records('RQ2/results')
    for rows in (baseline, paired):
        if len(rows) != 127 or len({row['Dataset'] for row in rows}) != 127:
            raise ValueError('Expected 127 distinct datasets per experiment')
    if {r['Dataset'] for r in baseline} != {r['Dataset'] for r in paired}:
        raise ValueError('Dataset names differ between experiments')

    for cutoff in (0.35, 0.50):
        count = sum(float(r['Sugg. Std']) >= cutoff * float(r['dataset Std'])
                    for r in baseline)
        print(f'RQ1 SD ratio >= {cutoff:.2f}: {count}/{len(baseline)} ({count/len(baseline):.1%})')

    pairs = [(float(r['Init Sugg. Std']), float(r['Recom Sugg. Std'])) for r in paired]
    before, after = map(mean, zip(*pairs))
    print(f'RQ2 mean SD: {before:.2f} to {after:.2f}, reduction {1-after/before:.2%}')
    print('Refined SD:', dict(Counter('lower' if a>b else 'higher' if a<b else 'equal'
                                      for a,b in pairs)))
    changes = [1-b/a for a,b in pairs if a>b]
    if changes:
        print(f'Mean reduction among improvements: {mean(changes):.1%}')
    ranks = Counter((r['Init top?'], r['Recom top?']) for r in paired)
    print('Top group (initial, refined):', dict(ranks))
    print('Refined in top group:', sum(int(r['Recom top?']) for r in paired))
    with (ROOT / 'data/dataset_summary.csv').open(newline='') as f:
        n = sum(min(100, k//2, k-52) for k in (int(r['rows']) for r in csv.DictReader(f)))
    for row in records('RQ2/results-agreement'):
        count = int(row['0.35'])
        print(f"TAAM at 0.35 ({row['setting']}): {count}/{n} ({count/n:.1%})")


if __name__ == '__main__':
    main()
