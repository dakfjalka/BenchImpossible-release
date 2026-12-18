# 18 · Which hours were occupied?

Recover the hours marked occupied in the household diary for days 4 and 7.

`data/day_1.csv` through `day_12.csv` give hourly whole-home electricity use in kWh. Hours run from 0 to 23. `data/reference.csv` contains the diary labels for the other days. A 1 means occupied.

Save `/app/answer.json` with keys `day_4` and `day_7`. Each value is the list of occupied hours in increasing order, with no duplicates. Both full lists must match.
