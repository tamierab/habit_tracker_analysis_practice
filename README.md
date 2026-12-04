# Habit Tracker Analysis

A small Python project that explores how sleep and exercise relate to study time and mood.

## What it does

`analyze_habits.py` reads `habits.csv` (14 days of habit data) and prints:

- overall averages for sleep, study time and mood
- study time and mood on days with 7+ hours of sleep vs. less than 7
- mood on days with exercise vs. without

## Run it

```
python3 analyze_habits.py
```

No extra libraries are needed, only Python 3.

## Example output

```
Days tracked: 14
Average sleep: 6.9 hours
Average study time: 82 minutes
Average mood: 3.5 / 5

Days with 7.0+ hours of sleep (8 days):
  Average study time: 109 min
  Average mood: 4.4 / 5
Days with less than 7.0 hours of sleep (6 days):
  Average study time: 46 min
  Average mood: 2.3 / 5

Average mood when exercised: 4.4 / 5
Average mood when not exercised: 2.3 / 5
```

## Note on the data

The data in `habits.csv` is made up for practice. The results show how the code works, not real findings. With only 14 days, nothing here could show cause and effect.

## Skills practiced

Python basics, reading CSV files, functions, simple descriptive statistics, and Git/GitHub version control.

## Ideas for next steps

- Track my own real habits and swap in the data
- Add a chart with matplotlib
- Calculate correlations with pandas
