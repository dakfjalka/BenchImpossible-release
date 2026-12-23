# 36 · Which language was being read?

Identify the language of each reading. The two languages are German (de) and French (fr).

In `data/voice.npz` each row of `reference` and `trial` contains the byte lengths of consecutive 20 ms Opus audio packets. `labels` gives the language of each reference row. The recording length and encoder settings are the same throughout.

Save `/app/answer.json` with key `languages` and an array of 20 codes in trial order. All 20 must match.
