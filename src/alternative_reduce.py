#!/usr/bin/env python3

# command line args
import argparse
parser = argparse.ArgumentParser()
parser.add_argument('hashtags', nargs='+')
parser.add_argument('--input_folder', default='outputs')
parser.add_argument('--output_path', default='alternative_reduce.png')
parser.add_argument('--log', action='store_true', help='use a log scale on the y-axis')
args = parser.parse_args()

# imports
import os
import re
import json
import datetime
from collections import defaultdict
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from matplotlib import font_manager
from matplotlib.ticker import FuncFormatter

# use a font that has Korean characters, if one is installed
installed = {f.name for f in font_manager.fontManager.ttflist}
for name in ['Noto Sans CJK KR', 'Noto Sans CJK JP', 'Noto Sans CJK SC', 'Noto Sans CJK TC', 'Malgun Gothic', 'NanumGothic', 'UnDotum']:
    if name in installed:
        plt.rcParams['font.family'] = [name, 'DejaVu Sans']
        break

hashtags = [h.lower() for h in args.hashtags]

# scan the outputs folder: counts[hashtag][date] = tweets that day
counts = defaultdict(dict)
dates = []
for filename in sorted(os.listdir(args.input_folder)):
    match = re.match(r'geoTwitter(\d\d)-(\d\d)-(\d\d)\.zip\.lang$', filename)
    if not match:
        continue
    yy, mm, dd = match.groups()
    date = datetime.date(2000 + int(yy), int(mm), int(dd))
    dates.append(date)

    with open(os.path.join(args.input_folder, filename)) as f:
        day = json.load(f)

    # every matching tweet is counted once under its language,
    # so adding up the languages gives the total for that day
    for hashtag in hashtags:
        counts[hashtag][date] = sum(day.get(hashtag, {}).values())

print(f'read {len(dates)} days from {args.input_folder}/')

# plot one line per hashtag
colors = ['#2a78d6', '#eb6834', '#1baf7a', '#eda100', '#e87ba4', '#008300']
fig, ax = plt.subplots(figsize=(12, 6))
for i, hashtag in enumerate(hashtags):
    ys = [counts[hashtag].get(d, 0) for d in dates]
    print(f'{hashtag}: {sum(ys):,} tweets total')
    if sum(ys) == 0:
        print(f'  warning: {hashtag} never appears; is it in the hashtags file?')
    ax.plot(dates, ys, label=hashtag, linewidth=2, color=colors[i % len(colors)])

# real month names on the x-axis instead of day numbers
ax.xaxis.set_major_locator(mdates.MonthLocator())
ax.xaxis.set_major_formatter(mdates.DateFormatter('%b'))
ax.set_xlim(datetime.date(2020, 1, 1), datetime.date(2020, 12, 31))

if args.log:
    ax.set_yscale('log')
ax.yaxis.set_major_formatter(FuncFormatter(lambda y, _: f'{int(y):,}'))

ax.set_xlabel('Date (2020)')
ax.set_ylabel('Number of tweets per day')
ax.set_title('Daily tweets containing each hashtag in 2020')
ax.legend()
ax.grid(color='#dddddd')
ax.set_axisbelow(True)
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
fig.tight_layout()

fig.savefig(args.output_path, dpi=150)
print('saved', args.output_path)
