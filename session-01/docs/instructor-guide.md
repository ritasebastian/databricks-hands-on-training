# Instructor guide — 60 minutes

Prework: participants create their accounts and install the CLI. Instructor imports and dry-runs the notebooks on a fresh beginner schema. Keep a completed workspace available for demonstration.

| Minutes | Activity |
|---|---|
| 0–5 | Introduce Lakehouse, Spark, Delta, Unity Catalog |
| 5–12 | Verify accounts, browse UI, import notebooks |
| 12–20 | OAuth CLI and one REST GET (demo if needed) |
| 20–30 | Notebooks 01–03: SQL, schema, volumes, Delta |
| 30–39 | Notebook 04: batch CSV ingestion |
| 39–47 | Notebook 05: incremental MERGE |
| 47–57 | Notebooks 06–07: streaming files and checkpoint |
| 57–60 | Notebook 08: Gold report, recap |

Do not run 09 during class. Timing assumes prework and ready compute. If streaming startup is slow, show the first and second runs in the instructor workspace and leave the remaining exercise as homework.

Teaching prompts: explain each Markdown cell, ask what output is expected, run the next code cell, inspect the results in Catalog Explorer. Show raw volume files and Delta tables. Compare the initial T002 amount ($120) and final ($150). Explain that streaming target is separate from the batch/Silver demonstration. Do not present this as a production-grade pipeline.
