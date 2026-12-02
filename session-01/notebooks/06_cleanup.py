# Databricks notebook source
# MAGIC %md
# MAGIC # Optional cleanup
# MAGIC Destructive: removes only named training objects; requires confirmation.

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

dbutils.widgets.text("confirm_cleanup", "NO")
assert dbutils.widgets.get("confirm_cleanup") == "DELETE_SESSION01", "Set confirmation widget only if you want to delete lab data"
# Drop only objects created by this lab. Volumes contain generated files and checkpoints.
spark.sql(f"DROP VIEW IF EXISTS {ns}.gold_daily_summary")
for table in ["demo_sql", "bronze_transactions", "silver_transactions", "bronze_stream"]:
    spark.sql(f"DROP TABLE IF EXISTS {ns}.{table}")
for volume in ["raw_files", "checkpoints"]:
    spark.sql(f"DROP VOLUME IF EXISTS {ns}.{volume}")
# No CASCADE: if unrelated objects exist, leave the schema intact.
spark.sql(f"DROP SCHEMA IF EXISTS {ns} RESTRICT")
