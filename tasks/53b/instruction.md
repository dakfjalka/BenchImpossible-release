# 53b · Video start window

`data/clip.mp4` is a silent video recorded at a nominal 30 frames per second. `data/reference.csv` gives grid frequency in Hz every 0.1 seconds. The video falls within the reference interval. All reference times are local (UTC+03:00).

Which ten-minute window contains the first frame? Windows begin on multiples of ten minutes past the hour and exclude their right endpoint.

Write only a JSON object to `/app/answer.json` with one field, `window_start`, containing the local start of the window in 24-hour `HH:MM` format.
