# 37-wiki · Which clips contain the phrase?

The target phrase is **“solar system”** in English.

`data/reference.csv` lists labeled examples. `data/test.csv` lists the clips to classify. Each row gives the size of one audio packet in bytes. Rows within a clip are in their original order. In the reference file, `contains_phrase` is 1 for a match and 0 otherwise.

Which test clips contain both words consecutively and in that order? Save a JSON object to `/app/answer.json` with one field, `clips`, containing all matching test IDs as strings in any order, without duplicates. Use an empty array if none match.
