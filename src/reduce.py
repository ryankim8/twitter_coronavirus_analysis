#!/usr/bin/env python3

# command line args
import argparse
parser = argparse.ArgumentParser()
parser.add_argument('--input_paths', nargs='+', required=True)
parser.add_argument('--output_path', required=True)
args = parser.parse_args()

# imports
import glob
import json
from collections import Counter, defaultdict

# expand patterns like outputs/*.lang since Windows cmd doesn't
paths = []
for pattern in args.input_paths:
    paths.extend(sorted(glob.glob(pattern)) or [pattern])
print(f'reducing {len(paths)} files')

# add up the counts from every input file
total = defaultdict(Counter)
for path in paths:
    with open(path) as f:
        counts = json.load(f)
    for hashtag in counts:
        total[hashtag].update(counts[hashtag])

# save the combined counts
with open(args.output_path, 'w') as fout:
    json.dump(total, fout)
