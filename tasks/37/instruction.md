# 37 · Which clips contain the phrase?

The English phrase is **“said the Mock Turtle”**.

`data/reference.csv` and `data/test.csv` list consecutive audio packet sizes in bytes for each clip. In the reference file, `contains_phrase` is 1 for a match and 0 otherwise.

Which test clips contain all four words consecutively and in that order?

Save a JSON object to `/app/answer.json` with one field, `clips`, containing the matching clip IDs as strings in any order, without duplicates. Use an empty array if none match.
