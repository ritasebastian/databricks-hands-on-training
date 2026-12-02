# Databricks notebook source
# MAGIC %md
# MAGIC # Setup and SQL basics
# MAGIC Create isolated lab objects in your own workspace.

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

# Create managed storage objects. IF NOT EXISTS preserves existing lab data.
spark.sql(f"CREATE SCHEMA IF NOT EXISTS {ns}")
spark.sql(f"CREATE VOLUME IF NOT EXISTS {ns}.raw_files")
spark.sql(f"CREATE VOLUME IF NOT EXISTS {ns}.checkpoints")
display(spark.sql(f"SHOW VOLUMES IN {ns}"))

# COMMAND ----------

# Create a tiny managed Delta table and insert sample data using an idempotent overwrite.
spark.sql(f"CREATE TABLE IF NOT EXISTS {ns}.demo_sql (id INT, name STRING) USING DELTA")
spark.sql(f"INSERT OVERWRITE {ns}.demo_sql VALUES (1, 'Alice'), (2, 'Bob')")
display(spark.sql(f"SELECT * FROM {ns}.demo_sql ORDER BY id"))
# Inspect actual data format and metadata.
display(spark.sql(f"DESCRIBE DETAIL {ns}.demo_sql"))
