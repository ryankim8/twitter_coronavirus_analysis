## Coronavirus Twitter Analysis

Analysis of ~1.1 billion geotagged tweets from 2020 to track how coronavirus hashtags spread on social media, using a MapReduce approach in
Python.

## How it works

- **Map:** `src/map.py` processes one day of tweets and counts how often each hashtag was used, by language and by country. Then `run_maps.sh`
runs it on all 366 days in parallel using `nohup` and `&`.
- **Reduce:** `src/reduce.py` consolidates all daily counts into a year total.
- **Visualize:** `src/visualize.py` makes bar charts of the top 10 languages and countries for a hashtag.
- **Alternative reduce:** `src/alternative_reduce.py` plots daily usage of any specified hashtag across the year.

_Side note: The raw tweet dataset is on a private Ubuntu server, so the map step can only run there. However, `outputs/` contains the map results from `run_maps.sh` / `map.py`, so everything from step 3 onward can be run on any computer._

## How to run it

**1. Clone the repo**
````
git clone https://github.com/ryankim8/twitter_coronavirus.git
````


**2. Install matplotlib**

Windows:
````
pip install matplotlib
````
Linux:
````
sudo apt install python3-matplotlib
````


**3. Reduce the daily map results into yearly totals**
````
python3 src/reduce.py --input_paths outputs/*.lang --output_path reduced.lang
python3 src/reduce.py --input_paths outputs/*.country --output_path reduced.country
````


**4. Make bar charts for a hashtag**
````
python3 src/visualize.py --input_path reduced.lang --key '#coronavirus'
python3 src/visualize.py --input_path reduced.country --key '#coronavirus'
````
_Keep the quotes around the hashtag, or the shell treats `#` as a comment. Any hashtag in the `hashtags` file works._


**5. Plot daily usage of several hashtags across the year**
````
python3 src/alternative_reduce.py '#coronavirus' '#covid19' '#코로나바이러스'
````


**Optional: Add `--log` for a log-scale y-axis if hashtags seem smaller due to differing languages**
````
python3 src/alternative_reduce.py '#coronavirus' '#covid19' '#코로나바이러스' --log
````

## Results

### #coronavirus by language
![](img/reduced.lang_coronavirus.png)

### #coronavirus by country
![](img/reduced.country_coronavirus.png)

### #코로나바이러스 by language (#coronavirus in Korean)
![](img/reduced.lang_korean.png)

### #코로나바이러스 by country (#coronavirus in Korean)
![](img/reduced.country_korean.png)

### Daily usage of 3 example hashtags in 2020
![](img/alternative_reduce.png)
