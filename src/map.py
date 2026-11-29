#!/usr/bin/env python3

# command line args
import argparse
parser = argparse.ArgumentParser()
parser.add_argument('input_path')
parser.add_argument('--output_folder', default='outputs')
parser.add_argument('--hashtags_file', default='hashtags')
parser.add_argument('--numdp', type=int, default=None)  # for testing: lines per hour
args = parser.parse_args()

# imports
import os
import zipfile
import datetime
import json
import itertools
from collections import Counter, defaultdict

# load hashtags
with open(args.hashtags_file) as f:
    hashtags = [line.strip().lower() for line in f if line.strip()]

# counters: counter[hashtag][lang_or_country] = count
counter_lang = defaultdict(Counter)
counter_country = defaultdict(Counter)

# loop over each hour's file in the zip
with zipfile.ZipFile(args.input_path) as archive:
    for filename in archive.namelist():
        print(datetime.datetime.now(), args.input_path, filename, flush=True)
        with archive.open(filename) as f:
            for line in itertools.islice(f, args.numdp):

                # parse the tweet; skip malformed lines
                try:
                    tweet = json.loads(line)
                except json.JSONDecodeError:
                    continue

                text = (tweet.get('text') or '').lower()
                lang = tweet.get('lang') or 'unknown'

                place = tweet.get('place') or {}
                country = place.get('country_code') or None

                # search hashtags
                for hashtag in hashtags:
                    if hashtag in text:
                        counter_lang[hashtag][lang] += 1
                        if country:
                            counter_country[hashtag][country] += 1

# save results
os.makedirs(args.output_folder, exist_ok=True)
base = os.path.join(args.output_folder, os.path.basename(args.input_path))

with open(base + '.lang', 'w') as fout:
    json.dump(counter_lang, fout)

with open(base + '.country', 'w') as fout:
    json.dump(counter_country, fout)
