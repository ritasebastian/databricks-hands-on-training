# Concepts and practice

Catalog → schema → tables and volumes. A volume stores files; a table exposes rows and columns. Delta adds transaction support and history. Bronze holds the initial raw snapshot, Silver holds valid transactions with updates, Gold is an aggregate view. Streaming uses a separate Bronze table in this lab.

Batch reads all records from a snapshot. Incremental MERGE processes supplied changes; this lab does not automatically discover changes. Auto Loader discovers new files and uses a checkpoint to remember progress. AvailableNow stops after processing available input.

## Exercises and answers
1. After 03, select Bob: `SELECT * FROM demo_sql WHERE name = 'Bob';` → one row.
2. After 04, count Bronze: `SELECT COUNT(*) FROM bronze_transactions;` → 3.
3. After 05, filter amounts above 100: `SELECT * FROM silver_transactions WHERE amount > 100;` → T002 and T004.
4. After 07, repeat the streaming write cell (not the file creation cell). Count stays 3.
5. After 08, `SELECT * FROM gold_merchant_summary ORDER BY total_amount DESC;` → Market 280, Books 180, Coffee 50.

Advanced topics deferred: CDF, SCD Type 2, automated orchestration, continuous streaming and production error handling.
