# Session 01 — First Databricks lakehouse (60 minutes)
## Start here
1. [Account, CLI and REST API setup](docs/account-and-api-setup.md) (install CLI before class).
2. Download this repository as ZIP and extract it. In Databricks Workspace, import `notebooks/` Python source files individually, or import the notebook directory using the CLI: `databricks workspace import-dir ./notebooks /Workspace/Users/YOUR_EMAIL/session01 --profile training` (run from session-01 and replace email).
3. Open each notebook, select serverless compute, and run cells in order. Start with 01; each notebook independently resolves its catalog via the widget. Set the same catalog in each notebook if the default is not your writable workspace catalog.
4. Run 01 → 02 → 03 → 04 → 05. Notebook 06 is optional destructive cleanup; never run it before validation.

The notebooks generate the same synthetic files as `data/` directly in managed volumes, so no manual upload is required. To demonstrate manual upload, use Catalog Explorer or `databricks fs cp` as described in the setup guide. The batch and streaming bronze tables are independent demo branches; streaming records are not merged into Silver in this introductory lab.

| Notebook | Outcome |
|---|---|
| 01 | Schema, raw volume, checkpoints volume, SQL demo table |
| 02 | Three raw transactions, three silver rows, gold view |
| 03 | One update, two inserts; five silver rows, total 510.00 |
| 04 | Two streaming runs; 2 then 3 rows; repeat remains 3 |
| 05 | Assertions and table history |
| 06 | Explicitly confirmed cleanup of lab objects |

[Instructor guide](docs/instructor-guide.md) · [Concepts and exercises](docs/concepts-and-exercises.md)

**Reruns:** 02 overwrites its two demo tables; run 03 again afterward. 03 is repeatable. 04 uses persistent checkpoints; on a completed lab rerun counts may already be 3. For a clean replay use 06 then 01–05. Do not delete a checkpoint alone or overwrite files already consumed by Auto Loader.

**Scope:** designed for serverless Free Edition; no external cloud storage, Kafka or paid services. Scripts are reviewed locally, not executed on a live Databricks workspace. AvailableNow is finite incremental streaming, not continuous real-time.
