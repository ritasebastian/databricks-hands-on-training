# Concepts and exercises
Unity Catalog → catalog → schema → tables/views/volumes. Volume files are inputs; Delta tables are transactional structured data. Spark executes transformations; SQL warehouses execute SQL workloads. Bronze retains raw input, Silver represents the latest validated transaction, Gold summarizes Silver. Here Bronze batch and Bronze stream are independent examples.

| Pattern | Input | Processing | State |
|---|---|---|---|
| Batch | Full CSV snapshot | read, overwrite | none |
| Incremental | Small change CSV | MERGE by transaction_id | target table |
| Streaming | Newly arriving JSON files | Auto Loader + AvailableNow | checkpoint |

## Exercises
1. Query transactions > 100 (after MERGE: check the data yourself; see answer below).
2. Group by merchant and calculate count and sum.
3. Rerun notebook 03. Why is the count still five?
4. Rerun only the streaming function cell without adding files. Why is count unchanged?
5. Explore `DESCRIBE HISTORY` and `DESCRIBE DETAIL` on a Delta table.
6. Discuss how you would schedule ingestion and monitor failures; no need to create an always-running job.

## Answers
1. Strictly greater than 100: transactions T002 (150) and T004 (130), total 280. (100 itself is excluded.)
2. See gold view and adapt GROUP BY merchant.
3. Key-based MERGE updates existing keys rather than inserting duplicates.
4. The checkpoint tracks already processed input.

Future session: Change Data Feed, SCD Type 1/2, orchestration, data quality and deployment bundles.
