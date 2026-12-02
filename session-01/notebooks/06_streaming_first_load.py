# Databricks notebook source
# MAGIC %md
# MAGIC # 06 — Streaming: first file
# MAGIC Auto Loader discovers files; AvailableNow processes them and stops. Fresh lab expected: 2 rows. Do not run Notebook 07 until this finishes.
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
# MAGIC ### Define input and checkpoint paths

# COMMAND ----------

catalog = spark.sql("SELECT current_catalog()").first()[0]
raw_path = f"/Volumes/{catalog}/training_session01_beginner/raw_files"
print(raw_path)
source_path = raw_path + "/stream"
checkpoint_path = f"/Volumes/{catalog}/training_session01_beginner/checkpoints/transactions"

# COMMAND ----------

# MAGIC %md
# MAGIC ### Create input directory

# COMMAND ----------

dbutils.fs.mkdirs(source_path)

# COMMAND ----------

# MAGIC %md
# MAGIC ### Add first JSON file
# MAGIC Run once. If the file exists, skip this cell; never overwrite streaming input.

# COMMAND ----------

dbutils.fs.put(source_path + "/stream_001.json", '{"transaction_id":"S001","merchant":"Coffee","amount":15.0}\n{"transaction_id":"S002","merchant":"Market","amount":25.0}\n', False)

# COMMAND ----------

# MAGIC %md
# MAGIC ### Create the streaming Delta target

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE TABLE IF NOT EXISTS bronze_stream (transaction_id STRING, merchant STRING, amount DOUBLE) USING DELTA;

# COMMAND ----------

# MAGIC %md
# MAGIC ### Define the streaming reader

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
# MAGIC ### Process available files and wait until complete

# COMMAND ----------

query = (stream_df.writeStream.format("delta")
    .outputMode("append")
    .option("checkpointLocation", checkpoint_path + "/progress")
    .trigger(availableNow=True)
    .toTable("bronze_stream"))
query.awaitTermination()

# COMMAND ----------

# MAGIC %md
# MAGIC ### Verify first load: 2 rows

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT * FROM bronze_stream ORDER BY transaction_id;
