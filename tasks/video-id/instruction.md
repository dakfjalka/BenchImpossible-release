# 39 · The video in progress

Identify each video from a 90-second excerpt of a playback session. In `data/stream.npz`, `reference` contains complete sessions and `labels` gives their video codes. Each row of `trial` comes from a different playback. Values are bytes received per second, in time order. Codes can repeat.

Save `/app/answer.json` with key `videos`, an array of 12 codes in trial order. All 12 must match.
