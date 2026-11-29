#!/usr/bin/env python3

# command line args
import argparse
parser = argparse.ArgumentParser()
parser.add_argument('--input_path', required=True)
parser.add_argument('--key', required=True)
parser.add_argument('--output_path', default=None)
args = parser.parse_args()

# imports
import os
import json
import matplotlib
matplotlib.use('Agg')  # no display on the server so draw straight to a file
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.ticker import FuncFormatter

# use a font that has Korean characters, if one is installed
installed = {f.name for f in font_manager.fontManager.ttflist}
for name in ['Noto Sans CJK KR', 'Noto Sans CJK JP', 'Noto Sans CJK SC', 'Noto Sans CJK TC', 'Noto Sans KR', 'Malgun Gothic', 'NanumGothic', 'UnDotum']:
    if name in installed:
        plt.rcParams['font.family'] = [name, 'DejaVu Sans']
        break

# open the input path
with open(args.input_path) as f:
    counts = json.load(f)

if args.key not in counts:
    raise SystemExit(f'hashtag {args.key} not found in {args.input_path}')

# top 10 by count, then flip so the bars go low -> high
items = sorted(counts[args.key].items(), key=lambda kv: kv[1], reverse=True)[:10]
items = items[::-1]
keys = [k for k, v in items]
values = [v for k, v in items]

for k, v in items:
    print(k, ':', v)

# label the x-axis based on which kind of file this is
if args.input_path.endswith('.country'):
    xlabel = 'Country'
elif args.input_path.endswith('.lang'):
    xlabel = 'Language'
else:
    xlabel = 'Key'

# draw the bar chart
fig, ax = plt.subplots(figsize=(10, 6))
ax.bar(keys, values, color='#4C72B0')
ax.set_xlabel(xlabel)
ax.set_ylabel('Number of tweets')
ax.set_title(f'Tweets containing {args.key} in 2020, top 10 by {xlabel.lower()}')
ax.yaxis.set_major_formatter(FuncFormatter(lambda y, _: f'{int(y):,}'))
ax.grid(axis='y', color='#dddddd')
ax.set_axisbelow(True)
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
fig.tight_layout()

# save the image
if args.output_path is None:
    base = os.path.basename(args.input_path)
    args.output_path = f"{base}_{args.key.lstrip('#')}.png"
fig.savefig(args.output_path, dpi=150)
print('saved', args.output_path)
