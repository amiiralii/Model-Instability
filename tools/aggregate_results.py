"""Build the recommendation summaries from complete, per-dataset records."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def aggregate(rq):
    folder = ROOT / rq / 'results'
    inputs = sorted(folder.glob('*.csv'))
    datasets = {p.name for p in (ROOT / 'data/optimize').glob('*/*.csv')}
    if len(datasets) != 127 or {p.name for p in inputs} != datasets:
        raise ValueError(f'{rq} needs one result per dataset')
    rows = []
    for path in inputs:
        row = {}
        for line in path.read_text().splitlines():
            key, value = line.split(',', 1)  # Keep the full list of 20 scores.
            row[key.strip()] = value.strip()
        if row['Dataset'] != path.stem or (rows and row.keys() != rows[0].keys()):
            raise ValueError(f'Inconsistent result in {path}')
        rows.append(row)
    out = folder / 'aggregates/aggregated.csv'
    out.parent.mkdir(exist_ok=True)
    with out.open('w', newline='') as target:
        writer = csv.DictWriter(target, fieldnames=rows[0], lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)
    print(f'{rq}: {len(rows)} datasets')


if __name__ == '__main__':
    for rq in ('RQ1', 'RQ2'):
        aggregate(rq)
