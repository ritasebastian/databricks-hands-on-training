# Databricks notebook source
# MAGIC %md
# MAGIC # Incremental MERGE
# MAGIC Update one transaction and insert two new ones.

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

# Simulate an incoming change file with one existing key and two new keys.
dbutils.fs.mkdirs(raw + "/incremental")
path = raw + "/incremental/changes.csv"
dbutils.fs.put(path, 'transaction_id,merchant,amount,transaction_date\nT002,Market,150.00,2026-12-01\nT004,Market,130.00,2026-12-02\nT005,Books,100.00,2026-12-02\n', True)
transaction_schema = "transaction_id STRING, merchant STRING, amount DECIMAL(12,2), transaction_date DATE"
changes = spark.read.option("header", True).option("mode", "FAILFAST").schema(transaction_schema).csv(path)
from pyspark.sql import functions as F
changes = changes.filter(F.col("transaction_id").isNotNull() & F.col("merchant").isNotNull() & F.col("transaction_date").isNotNull() & (F.col("amount") > 0))
assert changes.count() == changes.select("transaction_id").distinct().count()
changes.createOrReplaceTempView("session01_changes")
display(changes)

# COMMAND ----------

# MERGE implements latest-value (SCD Type 1-like) behavior for this ordered demo.
# Production pipelines need event ordering and explicit handling of late updates/deletes.
spark.sql(f"""MERGE INTO {ns}.silver_transactions AS target
USING session01_changes AS source
ON target.transaction_id = source.transaction_id
WHEN MATCHED AND (NOT (target.amount <=> source.amount) OR NOT (target.merchant <=> source.merchant) OR NOT (target.transaction_date <=> source.transaction_date)) THEN UPDATE SET
  target.merchant = source.merchant,
  target.amount = source.amount,
  target.transaction_date = source.transaction_date
WHEN NOT MATCHED THEN INSERT (transaction_id, merchant, amount, transaction_date)
VALUES (source.transaction_id, source.merchant, source.amount, source.transaction_date)""")
display(spark.sql(f"SELECT * FROM {ns}.silver_transactions ORDER BY transaction_id"))
display(spark.sql(f"SELECT * FROM {ns}.gold_daily_summary ORDER BY transaction_date"))
assert spark.table(f"{ns}.silver_transactions").count() == 5
