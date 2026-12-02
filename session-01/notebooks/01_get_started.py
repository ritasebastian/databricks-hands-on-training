# Databricks notebook source
# MAGIC %md
# MAGIC # 01 — Your first Databricks notebook
# MAGIC Learn SQL, Python and Unity Catalog. No objects are created.
# MAGIC Run each cell from top to bottom. Stop if a cell fails.

# COMMAND ----------

# MAGIC %md
# MAGIC ### Say hello with Python

# COMMAND ----------

print("Hello, Databricks!")

# COMMAND ----------

# MAGIC %md
# MAGIC ### Run your first SQL query

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT 1 + 2 AS result;

# COMMAND ----------

# MAGIC %md
# MAGIC ### Find your current user and catalog

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT current_user(), current_catalog(), current_schema();

# COMMAND ----------

# MAGIC %md
# MAGIC ### List catalogs
# MAGIC Choose your writable workspace catalog (usually `workspace`), not `system` or a sample catalog. Write its name down.

# COMMAND ----------

# MAGIC %sql
# MAGIC SHOW CATALOGS;
