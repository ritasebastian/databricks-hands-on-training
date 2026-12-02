# Databricks notebook source
# MAGIC %md
# MAGIC # 05 — Incremental load with MERGE
# MAGIC Process one update and two inserts. Expected: 5 rows, $510. Rerun MERGE to see that rows are not duplicated.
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
# MAGIC ### Check the existing Silver table
# MAGIC Before the first merge: T002 is $120.

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT * FROM silver_transactions ORDER BY transaction_id;

# COMMAND ----------

# MAGIC %md
# MAGIC ### Locate the volume

# COMMAND ----------

catalog = spark.sql("SELECT current_catalog()").first()[0]
raw_path = f"/Volumes/{catalog}/training_session01_beginner/raw_files"
print(raw_path)

# COMMAND ----------

# MAGIC %md
# MAGIC ### Create the new CSV file

# COMMAND ----------

csv_data = 'transaction_id,merchant,amount,transaction_date\nT002,Market,150.00,2026-12-01\nT004,Market,130.00,2026-12-02\nT005,Books,100.00,2026-12-02\n'
dbutils.fs.put(raw_path + "/incremental.csv", csv_data, True)

# COMMAND ----------

# MAGIC %md
# MAGIC ### Read only the new file

# COMMAND ----------

changes = (spark.read.option("header", True)
           .schema('transaction_id STRING, merchant STRING, amount DECIMAL(12,2), transaction_date DATE')
           .csv(raw_path + "/incremental.csv"))
display(changes)

# COMMAND ----------

# MAGIC %md
# MAGIC ### Make the incoming records available to SQL
# MAGIC This temporary view belongs to this notebook session.

# COMMAND ----------

changes.createOrReplaceTempView("incoming_changes")

# COMMAND ----------

# MAGIC %md
# MAGIC ### Update matching IDs and insert new IDs

# COMMAND ----------

# MAGIC %sql
# MAGIC MERGE INTO silver_transactions AS target
# MAGIC USING incoming_changes AS source
# MAGIC ON target.transaction_id = source.transaction_id
# MAGIC WHEN MATCHED THEN UPDATE SET *
# MAGIC WHEN NOT MATCHED THEN INSERT *;

# COMMAND ----------

# MAGIC %md
# MAGIC ### Inspect the result
# MAGIC T002 is now $150; T004 and T005 are new.

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT * FROM silver_transactions ORDER BY transaction_id;

# COMMAND ----------

# MAGIC %md
# MAGIC ### Verify: 5 records, $510

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT COUNT(*) AS total_rows, SUM(amount) AS total_amount FROM silver_transactions;
