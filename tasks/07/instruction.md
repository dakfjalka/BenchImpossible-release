# 07 · The printed objects

Identify the part made in each of 14 print jobs. Two printers, L and R, made the same four designs.

`data/traces.npz` contains three-axis acceleration traces at 500 Hz, with axes job, sample and axis. `data/tickets.json` gives the printer and part for each reference and the printer for each trial. Each trace comes from a different job.

Save `/app/answer.json` with key `parts` and an array of 14 part codes in trial order. Use the reference codes. All 14 must match.
