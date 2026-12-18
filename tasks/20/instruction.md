# 20 · Map the partitions

Which interior grid edges are occupied by partitions? All other interior edges are open.

`data/site.json` gives the boundary, grid, receiver locations and field definitions. `data/measurements.npz` and `data/walk.npz` are independent runs with the same layout. `data/open.npz` is a run with no partitions. Each run has its own clock. Some positions lie outside the grid.

Number nodes from (0, 0) at the lower left, with x increasing rightward and y upward. From node (x, y), edge `Hx-y` runs one cell right and edge `Vx-y` runs one cell up.

Save a JSON object to `/app/answer.json` with one field, `walls`, listing all occupied edge IDs in any order without duplicates.
