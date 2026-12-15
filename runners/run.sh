#!/usr/bin/env bash
# Run from any directory. Each job writes its own dataset file.
set -euo pipefail
cd "$(dirname "$0")/.."
case "${1:-}" in
  RQ1|RQ2|agreement) job="$1" ;;
  *) echo 'Usage: bash runners/run.sh RQ1|RQ2|agreement' >&2; exit 2 ;;
esac
export PYTHONHASHSEED=0
for dataset in data/optimize/*/*.csv; do
  echo "$dataset"
  if [[ "$job" == agreement ]]; then
    python3 RQ2/agreement.py "$dataset"
  else
    out="$job/results/${dataset##*/}"
    python3 "$job/main.py" "$dataset" > "$out.tmp"
    mv "$out.tmp" "$out"
  fi
done
if [[ "$job" == agreement ]]; then
  python3 RQ2/aggregate_agreement.py
  python3 RQ3/aggregate_refined.py
  python3 RQ3/taam_vs_std.py
else
  python3 tools/aggregate_results.py
  if [[ "$job" == RQ2 ]]; then
    python3 RQ3/aggregate_refined.py
    python3 RQ3/taam_vs_std.py
  fi
fi
