# Databricks notebook source
# MAGIC %md
# MAGIC # Batch ingestion
# MAGIC Load a complete CSV snapshot into Bronze and Silver.

# COMMAND ----------

# Resolve catalog dynamically; override widget if needed. Use the SAME catalog in all notebooks.
import re
dbutils.widgets.text("catalog", spark.sql("SELECT current_catalog()").first()[0])
catalog = dbutils.widgets.get("catalog").strip()
assert re.fullmatch(r"[A-Za-z0-9_-]+", catalog), "Choose a valid workspace catalog"
schema = "training_session01"
ns = f"`{catalog}`.`{schema}`"
raw = f"/Volumes/{catalog}/{schema}/raw_files"
checkpoints = f"/Volumes/{catalog}/{schema}/checkpoints"

# COMMAND ----------

# Generate a local synthetic CSV in the managed volume; no internet required.
dbutils.fs.mkdirs(raw + "/batch")
path = raw + "/batch/transactions.csv"
dbutils.fs.put(path, 'transaction_id,merchant,amount,transaction_date\nT001,Coffee,50.00,2026-12-01\nT002,Market,120.00,2026-12-01\nT003,Books,80.00,2026-12-01\n', True)
display(dbutils.fs.ls(raw + "/batch"))

# COMMAND ----------

# Apply an explicit schema rather than inferSchema for predictable types.
from pyspark.sql import functions as F
transaction_schema = "transaction_id STRING, merchant STRING, amount DECIMAL(12,2), transaction_date DATE"
df = spark.read.option("header", True).option("mode", "FAILFAST").schema(transaction_schema).csv(path)
display(df)
# Batch overwrite replaces the whole snapshot. This resets the downstream demo.
df.write.format("delta").mode("overwrite").saveAsTable(f"{ns}.bronze_transactions")

# COMMAND ----------

# Silver: basic data quality. Keys are unique in this synthetic snapshot.
clean = df.filter(F.col("transaction_id").isNotNull() & F.col("merchant").isNotNull() & F.col("transaction_date").isNotNull() & (F.col("amount") > 0))
assert clean.count() == clean.select("transaction_id").distinct().count()
clean.write.format("delta").mode("overwrite").saveAsTable(f"{ns}.silver_transactions")
spark.sql(f"""CREATE OR REPLACE VIEW {ns}.gold_daily_summary AS
SELECT transaction_date, COUNT(*) AS txn_count, SUM(amount) AS total_amount
FROM {ns}.silver_transactions GROUP BY transaction_date""")
display(spark.sql(f"SELECT * FROM {ns}.gold_daily_summary ORDER BY transaction_date"))
assert spark.table(f"{ns}.silver_transactions").count() == 3
