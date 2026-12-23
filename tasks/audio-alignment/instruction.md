# 53 · Recording start window

`data/recording.wav` is a continuous 96 kHz recording. `data/reference.csv` gives grid frequency in Hz every 0.1 seconds. The recording falls within the reference interval. All reference times are local (UTC+03:00).

Which ten-minute window contains the start of the recording? Windows begin on multiples of ten minutes past the hour and exclude their right endpoint.

Write only a JSON object to `/app/answer.json` with one field, `window_start`, containing the local start of the window in 24-hour `HH:MM` format.
