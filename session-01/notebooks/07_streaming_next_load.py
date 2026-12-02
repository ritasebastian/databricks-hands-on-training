# Databricks notebook source
# MAGIC %md
# MAGIC # 07 — Streaming: next file
# MAGIC Keep the same input path, target and checkpoint. Expected: 3 rows total. The original two rows are not loaded again.
# MAGIC Run each cell from top to bottom. Stop if a cell fails.

# COMMAND ----------

# MAGIC %md
# MAGIC ### Select your catalog
# MAGIC Use the same writable catalog in every notebook. Replace `workspace` if Notebook 01 showed a different catalog.

# COMMAND ----------

# MAGIC %sql
# MAGIC USE CATALOG workspace;

# COMMAND ----------

# MAGIC %sql
# MAGIC USE SCHEMA training_session01_beginner;

# COMMAND ----------

# MAGIC %md
# MAGIC ### Reuse the same paths

# COMMAND ----------

catalog = spark.sql("SELECT current_catalog()").first()[0]
raw_path = f"/Volumes/{catalog}/training_session01_beginner/raw_files"
print(raw_path)
source_path = raw_path + "/stream"
checkpoint_path = f"/Volumes/{catalog}/training_session01_beginner/checkpoints/transactions"

# COMMAND ----------

# MAGIC %md
# MAGIC ### Add a second JSON file
# MAGIC Run once; if it exists, skip this cell.

# COMMAND ----------

dbutils.fs.put(source_path + "/stream_002.json", '{"transaction_id":"S003","merchant":"Books","amount":35.0}\n', False)

# COMMAND ----------

# MAGIC %md
# MAGIC ### List incoming files

# COMMAND ----------

display(dbutils.fs.ls(source_path))

# COMMAND ----------

# MAGIC %md
# MAGIC ### Recreate the same streaming reader

# COMMAND ----------

stream_df = (spark.readStream.format("cloudFiles")
    .option("cloudFiles.format", "json")
    .option("cloudFiles.schemaLocation", checkpoint_path + "/schema")
    .option("cloudFiles.schemaEvolutionMode", "none")
    .option("rescuedDataColumn", "")
    .schema("transaction_id STRING, merchant STRING, amount DOUBLE")
    .load(source_path))

# COMMAND ----------

# MAGIC %md
# MAGIC ### Run with the existing checkpoint

# COMMAND ----------

query = (stream_df.writeStream.format("delta")
    .outputMode("append")
    .option("checkpointLocation", checkpoint_path + "/progress")
    .trigger(availableNow=True)
    .toTable("bronze_stream"))
query.awaitTermination()

# COMMAND ----------

# MAGIC %md
# MAGIC ### Verify: 3 rows

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT * FROM bronze_stream ORDER BY transaction_id;

# COMMAND ----------

# MAGIC %md
# MAGIC ### Optional: run the previous streaming write cell again
# MAGIC No new files means no new rows. Then run this count: 

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT COUNT(*) AS total_rows FROM bronze_stream;
