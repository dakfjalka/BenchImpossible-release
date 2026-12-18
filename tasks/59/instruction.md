# 59 · Identify service workflows from continuous return traffic

A client calls three services in succession. Infer the ordered workflow of each test recording from the client-side traffic in `/app/data/observations.json`.

- `routes` maps 18 candidate codes (A through R) to ordered triples of service names. The 72 independent recordings in `reference` have a `workflow` code. The 18 recordings in `test` have no labels.
- Each `bins` array covers one complete recording. Time starts at the first request. Entry i (zero-based) covers the half-open interval from i/2 to (i+1)/2 seconds. The last bin includes the final reply.
- Each value is the **total number of bytes returned** to that client during the bin, rounded up to whole 1024-byte units after aggregation. Zero means no return traffic. Updates and final replies count. Client requests and service discovery are excluded.
- The clock runs continuously. A service can produce multiple bursts or a sustained stream, and silence can occur within a call. One bin may contain returns from consecutive services. No service identifiers or call boundaries are provided.

Write a single JSON object to `/app/answer.json` with only the field `workflows`, an array of 18 uppercase codes in test order. Codes can repeat or be absent. All entries must be correct.
