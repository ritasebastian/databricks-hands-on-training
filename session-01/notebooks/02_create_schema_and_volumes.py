# Databricks notebook source
# MAGIC %md
# MAGIC # 02 — Schema and volumes
# MAGIC Create a dedicated practice area. Expected: two managed volumes.
# MAGIC Run each cell from top to bottom. Stop if a cell fails.

# COMMAND ----------

# MAGIC %md
# MAGIC ### Choose the same writable catalog from Notebook 01
# MAGIC Replace workspace if necessary.

# COMMAND ----------

# MAGIC %sql
# MAGIC USE CATALOG workspace;

# COMMAND ----------

# MAGIC %md
# MAGIC ### Create a schema

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE SCHEMA IF NOT EXISTS training_session01_beginner;

# COMMAND ----------

# MAGIC %md
# MAGIC ### Select the schema

# COMMAND ----------

# MAGIC %sql
# MAGIC USE SCHEMA training_session01_beginner;

# COMMAND ----------

# MAGIC %md
# MAGIC ### Create a volume for input files

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE VOLUME IF NOT EXISTS raw_files;

# COMMAND ----------

# MAGIC %md
# MAGIC ### Create a volume for streaming checkpoints

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE VOLUME IF NOT EXISTS checkpoints;

# COMMAND ----------

# MAGIC %md
# MAGIC ### Verify both volumes

# COMMAND ----------

# MAGIC %sql
# MAGIC SHOW VOLUMES;

# COMMAND ----------

# MAGIC %md
# MAGIC ### Find the volume path

# COMMAND ----------

catalog = spark.sql("SELECT current_catalog()").first()[0]
raw_path = f"/Volumes/{catalog}/training_session01_beginner/raw_files"
print(raw_path)
