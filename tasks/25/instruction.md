# 25 · Where did the shadow move?

A hand moved in front of a tablet. Locate the tile with the largest decrease in reflected light and the tile with the largest increase for each change of pose.

In `data/glass.npz`, `patterns` holds pairs of complementary 32 by 32 display patterns. A +1 pixel lights up in the first exposure, a −1 pixel in the second. Each entry of `before` or `after` is the first ambient-light reading minus the second, with one row per pose and one column per pattern pair. Tiles are nonoverlapping 4 by 4 groups of pixels.

Save `/app/answer.json` with key `changes`, an array of ten rows in input order. Each row is [decrease row, decrease column, increase row, increase column]. Number tiles 1 through 8 downward and rightward from the upper left. All rows must match.
