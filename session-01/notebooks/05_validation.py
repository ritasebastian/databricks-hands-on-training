# Databricks notebook source
# MAGIC %md
# MAGIC # Validate results
# MAGIC Inspect rows, aggregates and Delta history.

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

from decimal import Decimal
silver = spark.table(f"{ns}.silver_transactions")
assert silver.count() == 5
assert silver.select("transaction_id").distinct().count() == 5
assert silver.agg({"amount":"sum"}).first()[0] == Decimal("510.00")
assert spark.table(f"{ns}.bronze_transactions").count() == 3
stream = spark.table(f"{ns}.bronze_stream")
assert stream.count() == stream.select("transaction_id").distinct().count() == 3
assert silver.filter("transaction_id = 'T002'").first().amount == Decimal("150.00")
print("All lab checks passed")

# COMMAND ----------

display(spark.sql(f"SELECT * FROM {ns}.silver_transactions WHERE amount > 100 ORDER BY amount DESC"))
display(spark.sql(f"SELECT merchant, COUNT(*) AS txn_count, SUM(amount) AS total_amount FROM {ns}.silver_transactions GROUP BY merchant ORDER BY merchant"))
display(spark.sql(f"DESCRIBE HISTORY {ns}.silver_transactions"))
