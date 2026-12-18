# 19 · When was live video being delivered?

Five home cameras were observed during the same 15 minutes. Recover the seconds in which each camera delivered live video to a client. Count a second if a new JPEG frame started in an ongoing or newly opened live stream. A single still-image request is not a stream.

Files A.csv through E.csv in `data/` give the total network bytes in both directions for each one-second interval. The first second is numbered zero.

Save `/app/answer.json` as an object keyed A through E. Each value must be the complete ascending list of matching second numbers with no duplicates. Use an empty list if none qualify. All five lists must match.
