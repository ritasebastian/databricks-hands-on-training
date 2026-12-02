# Databricks notebook source
# MAGIC %md
# MAGIC # 08 — Query your data
# MAGIC Use basic SQL for business reporting. Expected: 5 Silver transactions, $510 total; 3 separate streaming records.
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
# MAGIC ### Filter transactions above $100

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT * FROM silver_transactions WHERE amount > 100 ORDER BY amount DESC;

# COMMAND ----------

# MAGIC %md
# MAGIC ### Create a Gold reporting view

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE OR REPLACE VIEW gold_merchant_summary AS
# MAGIC SELECT merchant, COUNT(*) AS total_transactions, SUM(amount) AS total_amount
# MAGIC FROM silver_transactions GROUP BY merchant;

# COMMAND ----------

# MAGIC %md
# MAGIC ### Query the report

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT * FROM gold_merchant_summary ORDER BY total_amount DESC;

# COMMAND ----------

# MAGIC %md
# MAGIC ### Verify Silver totals

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT COUNT(*) AS total_rows, SUM(amount) AS total_amount FROM silver_transactions;

# COMMAND ----------

# MAGIC %md
# MAGIC ### Verify streaming totals (separate table)

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT COUNT(*) AS total_rows, SUM(amount) AS total_amount FROM bronze_stream;
