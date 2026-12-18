# 05 · What did the line say?

The line contains six characters. Any character in the sample set may occur more than once, including the space.

- `data/grid.csv` gives the pixelated line, one mean gray level per cell, in reading order.
- `data/samples.json` gives one sample per character. Rows run from top to bottom. Black is 0 and white is 255.
- `data/layout.json` gives the typesetting and grid measurements. The published gray levels allow a difference of up to 20 per cell.

Save a JSON object to `/app/answer.json` with one field, `text`, containing the exact six-character string.
