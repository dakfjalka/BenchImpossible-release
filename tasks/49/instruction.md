# 49 · Which resources slowed down under contention?

A foreground benchmark ran inside a container (`ct`) or a virtual machine (`vm`) with several scheduling policies. Identify which foreground throughputs fell to at most 80% of the corresponding isolated throughput. The outcome for each resource compares the median throughput under load with the median in isolation. Throughput itself is withheld.

In `/app/data/observations.json`, every case gives its environment and two sets of five paired measurements. `alone` is the isolated control for that environment and scheduling policy. `latencies` is measured with a background workload. Each pair is [compute probe p99 in milliseconds, storage probe p99 in microseconds]. The two sets have separate repetitions. Controls can be shared across workloads. Latency and throughput are distinct measurements.

Each case in `reference` includes a `resource` label. The four possibilities are `processor` (compute only), `storage` (storage only), `both` and `neither`. Labels may repeat. Infer one label for each of the 12 cases in `test`.

Write only one JSON object to `/app/answer.json` with the field `resources`, an array of 12 strings in test order. The entire array must be correct.
