# BenchImpossible tasks

Task names and IDs follow Appendix A of the paper. Select a task to read the full prompt.

## Office & workshop

| Task | Question | Environment | Grader | Paper ID |
|---|---|---|---|---|
| [Pen motion](tasks/pen-motion/instruction.md) | What word was written? | [Dockerfile](tasks/pen-motion/environment/Dockerfile) | [Verifier](tasks/pen-motion/tests/judge.py) | 01 |
| [Printer audio](tasks/printer-audio/instruction.md) | Four lines from a dot-matrix printer | [Dockerfile](tasks/printer-audio/environment/Dockerfile) | [Verifier](tasks/printer-audio/tests/judge.py) | 02 |
| [Typing sounds](tasks/typing-sounds/instruction.md) | What was typed? | [Dockerfile](tasks/typing-sounds/environment/Dockerfile) | [Verifier](tasks/typing-sounds/tests/judge.py) | 03 |
| [Redacted names](tasks/redacted-names/instruction.md) | Names omitted from two editions | [Dockerfile](tasks/redacted-names/environment/Dockerfile) | [Verifier](tasks/redacted-names/tests/judge.py) | 04 |
| [Mosaic text](tasks/mosaic-text/instruction.md) | What did the line say? | [Dockerfile](tasks/mosaic-text/environment/Dockerfile) | [Verifier](tasks/mosaic-text/tests/judge.py) | 05 |
| [Lens reflection](tasks/lens-reflection/instruction.md) | The line on the display | [Dockerfile](tasks/lens-reflection/environment/Dockerfile) | [Verifier](tasks/lens-reflection/tests/judge.py) | 06 |
| [Print vibration](tasks/print-vibration/instruction.md) | The printed objects | [Dockerfile](tasks/print-vibration/environment/Dockerfile) | [Verifier](tasks/print-vibration/tests/judge.py) | 07 |
| [3D printer position](tasks/3d-printer-position/instruction.md) | The missing run log | [Dockerfile](tasks/3d-printer-position/environment/Dockerfile) | [Verifier](tasks/3d-printer-position/tests/judge.py) | 07b |
| [Milling settings](tasks/milling-settings/instruction.md) | The missing mill log | [Dockerfile](tasks/milling-settings/environment/Dockerfile) | [Verifier](tasks/milling-settings/tests/judge.py) | 08 |
| [Robot motion](tasks/robot-motion/instruction.md) | Workcell transfers | [Dockerfile](tasks/robot-motion/environment/Dockerfile) | [Verifier](tasks/robot-motion/tests/judge.py) | 09 |
| [Music from video](tasks/music-from-video/instruction.md) | A tune on a packet | [Dockerfile](tasks/music-from-video/environment/Dockerfile) | [Verifier](tasks/music-from-video/tests/judge.py) | 10 |
| [Guitar notes](tasks/guitar-notes/instruction.md) | Notes in fourteen excerpts | [Dockerfile](tasks/guitar-notes/environment/Dockerfile) | [Verifier](tasks/guitar-notes/tests/judge.py) | 10b |
| [Gyroscope digits](tasks/gyroscope-digits/instruction.md) | Which digits were spoken? | [Dockerfile](tasks/gyroscope-digits/environment/Dockerfile) | [Verifier](tasks/gyroscope-digits/tests/judge.py) | 11 |
| [Dice rolls](tasks/dice-rolls/instruction.md) | Five rolls | [Dockerfile](tasks/dice-rolls/environment/Dockerfile) | [Verifier](tasks/dice-rolls/tests/judge.py) | 14b |
| [Shredded paper](tasks/shredded-paper/instruction.md) | Recover the page text | [Dockerfile](tasks/shredded-paper/environment/Dockerfile) | [Verifier](tasks/shredded-paper/tests/judge.py) | 15 |

## Home & travel

| Task | Question | Environment | Grader | Paper ID |
|---|---|---|---|---|
| [Kettle start](tasks/kettle-start/instruction.md) | When did the kettle start heating? | [Dockerfile](tasks/kettle-start/environment/Dockerfile) | [Verifier](tasks/kettle-start/tests/judge.py) | 16 |
| [Faucets](tasks/faucets/instruction.md) | Which faucet changed state? | [Dockerfile](tasks/faucets/environment/Dockerfile) | [Verifier](tasks/faucets/tests/judge.py) | 17 |
| [Occupancy](tasks/occupancy/instruction.md) | Which hours were occupied? | [Dockerfile](tasks/occupancy/environment/Dockerfile) | [Verifier](tasks/occupancy/tests/judge.py) | 18 |
| [Camera streams](tasks/camera-streams/instruction.md) | When was live video being delivered? | [Dockerfile](tasks/camera-streams/environment/Dockerfile) | [Verifier](tasks/camera-streams/tests/judge.py) | 19 |
| [Partitions](tasks/partitions/instruction.md) | Map the partitions | [Dockerfile](tasks/partitions/environment/Dockerfile) | [Verifier](tasks/partitions/tests/judge.py) | 20 |
| [Objects on grid](tasks/objects-on-grid/instruction.md) | Which object was in each cell? | [Dockerfile](tasks/objects-on-grid/environment/Dockerfile) | [Verifier](tasks/objects-on-grid/tests/judge.py) | 21 |
| [Occupied zones](tasks/occupied-zones/instruction.md) | Which zones were occupied? | [Dockerfile](tasks/occupied-zones/environment/Dockerfile) | [Verifier](tasks/occupied-zones/tests/judge.py) | 22 |
| [Reflected video](tasks/reflected-video/instruction.md) | The screen outside the field of view | [Dockerfile](tasks/reflected-video/environment/Dockerfile) | [Verifier](tasks/reflected-video/tests/judge.py) | 23 |
| [Surface vibration](tasks/surface-vibration/instruction.md) | The unmatched word | [Dockerfile](tasks/surface-vibration/environment/Dockerfile) | [Verifier](tasks/surface-vibration/tests/judge.py) | 24 |
| [Screen changes](tasks/screen-changes/instruction.md) | Where did the shadow move? | [Dockerfile](tasks/screen-changes/environment/Dockerfile) | [Verifier](tasks/screen-changes/tests/judge.py) | 25 |
| [Headset gestures](tasks/headset-gestures/instruction.md) | Three gestures in a headset | [Dockerfile](tasks/headset-gestures/environment/Dockerfile) | [Verifier](tasks/headset-gestures/tests/judge.py) | 26 |
| [App history](tasks/app-history/instruction.md) | Which apps were in front? | [Dockerfile](tasks/app-history/environment/Dockerfile) | [Verifier](tasks/app-history/tests/judge.py) | 27 |
| [Phone route](tasks/phone-route/instruction.md) | Which route was taken? | [Dockerfile](tasks/phone-route/environment/Dockerfile) | [Verifier](tasks/phone-route/tests/judge.py) | 28 |
| [Camera pose](tasks/camera-pose/instruction.md) | Locate the camera | [Dockerfile](tasks/camera-pose/environment/Dockerfile) | [Verifier](tasks/camera-pose/tests/judge.py) | 29 |
| [Street location](tasks/street-location/instruction.md) | Where and when were these photographs taken? | [Dockerfile](tasks/street-location/environment/Dockerfile) | [Verifier](tasks/street-location/tests/judge.py) | 30 |

## Web & data

| Task | Question | Environment | Grader | Paper ID |
|---|---|---|---|---|
| [Range queries](tasks/range-queries/instruction.md) | Order the records | [Dockerfile](tasks/range-queries/environment/Dockerfile) | [Verifier](tasks/range-queries/tests/judge.py) | 31 |
| [Deduplication](tasks/deduplication/instruction.md) | Find the original files | [Dockerfile](tasks/deduplication/environment/Dockerfile) | [Verifier](tasks/deduplication/tests/judge.py) | 33 |
| [Sample count](tasks/sample-count/instruction.md) | How many ratings? | [Dockerfile](tasks/sample-count/environment/Dockerfile) | [Verifier](tasks/sample-count/tests/judge.py) | 34 |
| [Query topics](tasks/query-topics/instruction.md) | Which topics were queried? | [Dockerfile](tasks/query-topics/environment/Dockerfile) | [Verifier](tasks/query-topics/tests/judge.py) | 35 |
| [Spoken language](tasks/spoken-language/instruction.md) | Which language was being read? | [Dockerfile](tasks/spoken-language/environment/Dockerfile) | [Verifier](tasks/spoken-language/tests/judge.py) | 36 |
| [Speech phrase](tasks/speech-phrase/instruction.md) | Which clips contain the phrase? | [Dockerfile](tasks/speech-phrase/environment/Dockerfile) | [Verifier](tasks/speech-phrase/tests/judge.py) | 37 |
| [Wiki phrase](tasks/wiki-phrase/instruction.md) | Which clips contain the phrase? | [Dockerfile](tasks/wiki-phrase/environment/Dockerfile) | [Verifier](tasks/wiki-phrase/tests/judge.py) | 37-wiki |
| [Chat operations](tasks/chat-operations/instruction.md) | Three conversations without message text | [Dockerfile](tasks/chat-operations/environment/Dockerfile) | [Verifier](tasks/chat-operations/tests/judge.py) | 38 |
| [Video ID](tasks/video-id/instruction.md) | The video in progress | [Dockerfile](tasks/video-id/environment/Dockerfile) | [Verifier](tasks/video-id/tests/judge.py) | 39 |
| [Cached pages](tasks/cached-pages/instruction.md) | Which pages were loaded? | [Dockerfile](tasks/cached-pages/environment/Dockerfile) | [Verifier](tasks/cached-pages/tests/judge.py) | 41 |
| [Screen stripes](tasks/screen-stripes/instruction.md) | What pattern was on the screen? | [Dockerfile](tasks/screen-stripes/environment/Dockerfile) | [Verifier](tasks/screen-stripes/tests/judge.py) | 41b |
| [Previous page](tasks/previous-page/instruction.md) | The page before the catalogue | [Dockerfile](tasks/previous-page/environment/Dockerfile) | [Verifier](tasks/previous-page/tests/judge.py) | 42 |

## Devices & compute

| Task | Question | Environment | Grader | Paper ID |
|---|---|---|---|---|
| [Network layers](tasks/network-layers/instruction.md) | A missing layer log | [Dockerfile](tasks/network-layers/environment/Dockerfile) | [Verifier](tasks/network-layers/tests/judge.py) | 43 |
| [GPU workloads](tasks/gpu-workloads/instruction.md) | Which program ran on the board? | [Dockerfile](tasks/gpu-workloads/environment/Dockerfile) | [Verifier](tasks/gpu-workloads/tests/judge.py) | 44 |
| [ESP32 steps](tasks/esp32-steps/instruction.md) | The controller run | [Dockerfile](tasks/esp32-steps/environment/Dockerfile) | [Verifier](tasks/esp32-steps/tests/judge.py) | 45 |
| [Training start](tasks/training-start/instruction.md) | Which windows contain the starts of the target operation? | [Dockerfile](tasks/training-start/environment/Dockerfile) | [Verifier](tasks/training-start/tests/judge.py) | 46 |
| [GPU settings](tasks/gpu-settings/instruction.md) | GPU decode settings across workloads | [Dockerfile](tasks/gpu-settings/environment/Dockerfile) | [Verifier](tasks/gpu-settings/tests/judge.py) | 47 |
| [Resource load](tasks/resource-load/instruction.md) | Which resources slowed down under contention? | [Dockerfile](tasks/resource-load/environment/Dockerfile) | [Verifier](tasks/resource-load/tests/judge.py) | 49 |
| [Camera grouping](tasks/camera-grouping/instruction.md) | Group the photographs by camera | [Dockerfile](tasks/camera-grouping/environment/Dockerfile) | [Verifier](tasks/camera-grouping/tests/judge.py) | 50 |
| [Display links](tasks/display-links/instruction.md) | Match fixed monitor and power measurement chains | [Dockerfile](tasks/display-links/environment/Dockerfile) | [Verifier](tasks/display-links/tests/judge.py) | 51 |
| [Radio links](tasks/radio-links/instruction.md) | Match fixed radio links across days | [Dockerfile](tasks/radio-links/environment/Dockerfile) | [Verifier](tasks/radio-links/tests/judge.py) | 52 |
| [Audio alignment](tasks/audio-alignment/instruction.md) | Recording start window | [Dockerfile](tasks/audio-alignment/environment/Dockerfile) | [Verifier](tasks/audio-alignment/tests/judge.py) | 53 |
| [Light alignment](tasks/light-alignment/instruction.md) | Video start window | [Dockerfile](tasks/light-alignment/environment/Dockerfile) | [Verifier](tasks/light-alignment/tests/judge.py) | 53b |

## AI services

| Task | Question | Environment | Grader | Paper ID |
|---|---|---|---|---|
| [Service timing](tasks/service-timing/instruction.md) | Recover the logged class of each timing batch | [Dockerfile](tasks/service-timing/environment/Dockerfile) | [Verifier](tasks/service-timing/tests/judge.py) | 54 |
| [Translation](tasks/translation/instruction.md) | Identify the target language of each translation batch | [Dockerfile](tasks/translation/environment/Dockerfile) | [Verifier](tasks/translation/tests/judge.py) | 55 |
| [Code prompts](tasks/code-prompts/instruction.md) | Match speculative decoding runs to candidate prompts | [Dockerfile](tasks/code-prompts/environment/Dockerfile) | [Verifier](tasks/code-prompts/tests/judge.py) | 56 |
| [Deployments](tasks/deployments/instruction.md) | Identify serving endpoints from streaming cadence | [Dockerfile](tasks/deployments/environment/Dockerfile) | [Verifier](tasks/deployments/tests/judge.py) | 57 |
| [Model ID](tasks/model-id/instruction.md) | Which model produced each batch? | [Dockerfile](tasks/model-id/environment/Dockerfile) | [Verifier](tasks/model-id/tests/judge.py) | 57-single |
| [App activity](tasks/app-activity/instruction.md) | Identify the activity in each mobile session | [Dockerfile](tasks/app-activity/environment/Dockerfile) | [Verifier](tasks/app-activity/tests/judge.py) | 58 |
| [Service routes](tasks/service-routes/instruction.md) | Identify service workflows from continuous return traffic | [Dockerfile](tasks/service-routes/environment/Dockerfile) | [Verifier](tasks/service-routes/tests/judge.py) | 59 |
