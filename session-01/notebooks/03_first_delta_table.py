# Databricks notebook source
# MAGIC %md
# MAGIC # 03 — Your first Delta table
# MAGIC Create a table, insert records and query them. Expected: Alice and Bob.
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
# MAGIC ### Create a managed Delta table

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE TABLE IF NOT EXISTS demo_sql (id INT, name STRING) USING DELTA;

# COMMAND ----------

# MAGIC %md
# MAGIC ### Insert two rows
# MAGIC Overwrite only this tiny practice table so rerunning does not duplicate rows.

# COMMAND ----------

# MAGIC %sql
# MAGIC INSERT OVERWRITE demo_sql VALUES (1, 'Alice'), (2, 'Bob');

# COMMAND ----------

# MAGIC %md
# MAGIC ### Read the table

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT * FROM demo_sql ORDER BY id;

# COMMAND ----------

# MAGIC %md
# MAGIC ### Filter rows

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT * FROM demo_sql WHERE id = 1;

# COMMAND ----------

# MAGIC %md
# MAGIC ### Look at Delta metadata

# COMMAND ----------

# MAGIC %sql
# MAGIC DESCRIBE DETAIL demo_sql;

# COMMAND ----------

# MAGIC %md
# MAGIC ### See table versions

# COMMAND ----------

# MAGIC %sql
# MAGIC DESCRIBE HISTORY demo_sql;
