# 07b · The missing run log

The five 120-second reference files in `data/` each represent a different 3D printer and motion program combination. They cover the same time interval in their respective runs.

Each 16-second file `Q01.wav` through `Q10.wav` comes from a separate repeat run. Its start falls on a multiple of 10 seconds within the reference interval. The interval starts at 0 seconds. Codes and start times may repeat.

Identify the reference code and start time for each query. Return a JSON object keyed by `Q01` through `Q10`. Each value must be a two-element array containing the reference filename without its extension and an integer start time in seconds.

Save your response in `/app/answer.json`.
