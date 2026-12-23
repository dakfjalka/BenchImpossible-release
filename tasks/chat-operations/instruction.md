# 38 · Three conversations without message text

Recover the ordered chat events in each of three independent sessions. Include all repeated actions and incoming messages.

`data/A.csv`, `B.csv` and `C.csv` each contain a continuous sequence of TLS records, giving direction relative to one client and byte length including the record header. `data/examples.json` contains single-event examples from other sessions on the same service. Each pair is [direction, bytes]. Users and rooms differ across sessions.

Use the example labels. `post` and `receive` refer to chat messages, `topic` sets a room topic and `read_topic` requests it. Save `/app/answer.json` as an object with keys `A`, `B` and `C`, each containing the corresponding array of event labels. All three sequences must match.
