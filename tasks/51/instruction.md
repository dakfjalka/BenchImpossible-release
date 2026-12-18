# 51 · Match fixed monitor and power measurement chains

Each round contains eight 30-second current traces from fixed workstations with the same monitor model (Dell U2713Hb). Match the same monitor, outlet and measurement channel across the two days. This can reflect meter, outlet, local conditions or monitor. The screen content, brightness and power state are unknown.

In `/app/data/round_A.csv` and `/app/data/round_B.csv`, each column is sampled at 6,400 Hz. Columns within a round may come from different times on that day. Do not assume that rows across columns are synchronized. Each column was separately converted to 16 equally populated rank bins (0 lowest, 15 highest) with equal values ranked in time order. Samples retain their temporal order.

Write a single JSON object to `/app/answer.json` with exactly one field, `matches`, an object mapping A1 through A8 to B1 through B8. Use every B label once. All eight matches must be correct.
