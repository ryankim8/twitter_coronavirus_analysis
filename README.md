# Coronavirus Twitter Analysis

I analyzed about 1.1 billion geotagged tweets from 2020 to track how coronavirus hashtags spread on social media, using a MapReduce approach in
Python.

## How it works

- **Map:** `src/map.py` processes one day of tweets and counts how often each hashtag was used, by language and by country. `run_maps.sh` runs it
on all 366 days in parallel using `nohup` and `&`.
- **Reduce:** `src/reduce.py` combines the daily results into yearly totals.
- **Visualize:** `src/visualize.py` makes bar charts of the top 10 languages and countries for a hashtag.
- **Alternative reduce:** `src/alternative_reduce.py` plots daily usage of several hashtags across the year.

## Results

### #coronavirus by language
![](reduced.lang_coronavirus.png)

### #coronavirus by country
![](reduced.country_coronavirus.png)

### #코로나바이러스 by language
![](reduced.lang_korean.png)

### #코로나바이러스 by country
![](reduced.country_korean.png)

### Daily hashtag usage in 2020
![](alternative_reduce.png)
