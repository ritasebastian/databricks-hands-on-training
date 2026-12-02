# Databricks notebook source
# MAGIC %md
# MAGIC # 04 — Batch load CSV to Delta
# MAGIC Read a complete CSV file. Expected: 3 rows, total $250. Rerunning resets Bronze and Silver to the initial snapshot.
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
# MAGIC ### Locate the input volume

# COMMAND ----------

catalog = spark.sql("SELECT current_catalog()").first()[0]
raw_path = f"/Volumes/{catalog}/training_session01_beginner/raw_files"
print(raw_path)

# COMMAND ----------

# MAGIC %md
# MAGIC ### Create a tiny CSV file
# MAGIC The data is embedded here; no manual upload is needed.

# COMMAND ----------

csv_data = 'transaction_id,merchant,amount,transaction_date\nT001,Coffee,50.00,2026-12-01\nT002,Market,120.00,2026-12-01\nT003,Books,80.00,2026-12-01\n'
dbutils.fs.put(raw_path + "/batch.csv", csv_data, True)

# COMMAND ----------

# MAGIC %md
# MAGIC ### List files in the volume

# COMMAND ----------

display(dbutils.fs.ls(raw_path))

# COMMAND ----------

# MAGIC %md
# MAGIC ### Read CSV into a Spark DataFrame

# COMMAND ----------

df = (spark.read.option("header", True)
      .schema('transaction_id STRING, merchant STRING, amount DECIMAL(12,2), transaction_date DATE')
      .csv(raw_path + "/batch.csv"))
display(df)

# COMMAND ----------

# MAGIC %md
# MAGIC ### Save the DataFrame as a Bronze Delta table

# COMMAND ----------

df.write.format("delta").mode("overwrite").saveAsTable("bronze_transactions")

# COMMAND ----------

# MAGIC %md
# MAGIC ### Query Bronze

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT * FROM bronze_transactions ORDER BY transaction_id;

# COMMAND ----------

# MAGIC %md
# MAGIC ### Create Silver with valid positive amounts

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE OR REPLACE TABLE silver_transactions USING DELTA AS
# MAGIC SELECT * FROM bronze_transactions WHERE amount > 0 AND transaction_id IS NOT NULL;

# COMMAND ----------

# MAGIC %md
# MAGIC ### Verify: 3 records, $250

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT COUNT(*) AS total_rows, SUM(amount) AS total_amount FROM silver_transactions;
