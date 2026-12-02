# Databricks notebook source
# MAGIC %md
# MAGIC # Auto Loader and Structured Streaming
# MAGIC Finite streaming micro-batches with a persistent checkpoint.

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

# Separate JSON source, schema metadata and checkpoint locations.
source = raw + "/stream"
state = checkpoints + "/auto_loader"
dbutils.fs.mkdirs(source)
spark.sql(f"CREATE TABLE IF NOT EXISTS {ns}.bronze_stream (transaction_id STRING, merchant STRING, amount DOUBLE) USING DELTA")

def add_file(name, payload):
    # Never overwrite a file that Auto Loader has already discovered.
    if name not in [f.name for f in dbutils.fs.ls(source)]:
        dbutils.fs.put(source + "/" + name, payload, False)

def ingest_available():
    # AvailableNow consumes currently available unprocessed files and terminates.
    stream = (spark.readStream.format("cloudFiles")
        .option("cloudFiles.format", "json")
        .option("cloudFiles.schemaLocation", state + "/schema")
        .option("cloudFiles.schemaEvolutionMode", "none")
        .option("rescuedDataColumn", "")
        .schema("transaction_id STRING, merchant STRING, amount DOUBLE")
        .load(source))
    query = (stream.writeStream.format("delta").outputMode("append")
        .option("checkpointLocation", state + "/checkpoint")
        .trigger(availableNow=True).toTable(f"{ns}.bronze_stream"))
    query.awaitTermination()
    display(spark.sql(f"SELECT * FROM {ns}.bronze_stream ORDER BY transaction_id"))
    return spark.table(f"{ns}.bronze_stream").count()

# COMMAND ----------

# First arrival: two rows (on a fresh lab).
add_file("stream_001.json", '{"transaction_id":"S001","merchant":"Coffee","amount":15.0}\n{"transaction_id":"S002","merchant":"Market","amount":25.0}\n')
first_count = ingest_available()
assert first_count in (2, 3), first_count
print("First run:", first_count)

# COMMAND ----------

# Second arrival: only the new file should be ingested.
add_file("stream_002.json", '{"transaction_id":"S003","merchant":"Books","amount":35.0}\n')
assert ingest_available() == 3

# COMMAND ----------

# No new files: same checkpoint means no additional rows.
assert ingest_available() == 3
print("Checkpoint validation passed")
