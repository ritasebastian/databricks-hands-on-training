# Databricks notebook source
# MAGIC %md
# MAGIC # 09 — Optional cleanup (DO NOT run during class)
# MAGIC Only run if you want to delete all objects and files from this dedicated lab schema. This is irreversible from the notebook. Make sure no other work is stored in it.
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
# MAGIC ### Inspect the schema first

# COMMAND ----------

# MAGIC %sql
# MAGIC SHOW TABLES;

# COMMAND ----------

# MAGIC %md
# MAGIC ### Inspect volumes

# COMMAND ----------

# MAGIC %sql
# MAGIC SHOW VOLUMES;

# COMMAND ----------

# MAGIC %md
# MAGIC ### Delete only the dedicated beginner schema
# MAGIC Run manually only after confirming the catalog and schema. This removes lab tables, views, volumes, files and checkpoints.

# COMMAND ----------

# Remove the leading # only when you are ready to delete the lab.
# spark.sql("DROP SCHEMA training_session01_beginner CASCADE")
