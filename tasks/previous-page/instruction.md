# 42 · The page before the catalogue

Which page did the browser open just before the catalogue in each group?

Each run starts with a fresh browser context. It opens one page, closes that tab, then opens the same catalogue in a new tab. Each group repeats one route. Routes may recur.

`data/catalog.json` lists the catalogue resources used by each possible preceding page. `data/loads.csv` contains one row per run, with elapsed load times in milliseconds for the catalogue resources. In the independent runs in `data/reference.csv`, the catalogue was the first page opened.

Save `/app/answer.json` with one key `pages`, an array of page codes in ascending group order. Every group must match.
