#!/usr/bin/env bash
# Bitmap arm: same brief, 3 seeds, 1536x896 (cover size). Logs wall-clock per image.
cd "$(dirname "$0")" || exit 1
for seed in 1 2 3; do
  start=$(date +%s)
  imgen - -W 1536 -H 896 --seed $seed -o chalkboard/bitmap/seed$seed.png < brief-chalkboard.txt > chalkboard/bitmap/seed$seed.log 2>&1
  echo "seed=$seed exit=$? seconds=$(( $(date +%s) - start ))" >> chalkboard/bitmap/timing.txt
done
