# Dispatch performance

The team wants to ship grouping and an optional persistent index together. Each new index needs a migration and invalidation on reassignment. The agreed goal is to finish a shift report in under 100 ms and list each stop once under its current driver, including shifts with reassignments. These are matched replays of the same two shifts on one device. The report was checked against the signed route sheet.

| Variant | Ordinary shift | With reassignment | Report |
| --- | --- | --- | --- |
| Original | 150 ms | 160 ms | Correct on both |
| Grouping only | 71 ms | 79 ms | Correct on both |
| Grouping and index | 70 ms | 80 ms | Correct on both |

One run per cell. The index owner cites a 2x speedup over the original. No larger workloads are planned.
