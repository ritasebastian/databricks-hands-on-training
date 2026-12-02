# Session 01 — Beginner Edition

## 1. Before class
Create your free account at https://www.databricks.com/learn/free-edition. Open your workspace and check that serverless notebooks are available. Optional: install CLI and authenticate using [account and API setup](docs/account-and-api-setup.md). You can finish the notebook lab without CLI access.

## 2. Import the notebooks
1. Download the project ZIP and extract it on your computer.
2. In Databricks, click Workspace, then your user folder. Create a folder named `session01-beginner`.
3. Open the folder, use its Import menu (often under the three-dot menu), select File, and select a `.py` file from `session-01/notebooks`. Repeat for each file in numerical order; if the UI supports multiple files, select them together. These are Databricks source notebooks, not ordinary Python scripts. Do not paste the entire source into one cell.
4. Alternatively, from the extracted repository root, use the CLI command below. Replace YOUR_EMAIL with your actual workspace user name. The profile must already be authenticated.

```bash
databricks workspace import-dir ./session-01/notebooks /Workspace/Users/YOUR_EMAIL/session01-beginner --profile training
```

5. Open Notebook 01, attach to serverless compute if prompted, and execute the first cell using Shift+Enter (or the cell Run button). Continue from top to bottom. Markdown cells explain each action. Do not proceed if a code cell fails. Once all cells in a notebook finish, open the next numbered notebook.
6. Notebook 01 lists your catalogs. In notebooks 02–09, edit `USE CATALOG workspace;` if your writable catalog has a different name. Use the same catalog throughout. Never choose `system` or a sample catalog. No external dependencies or data uploads are required.

## 3. Follow this order

| Notebook | Activity | Expected result |
|---|---|---|
| 01_get_started | Python, SQL, current catalog | Hello message; 1 + 2 = 3 |
| 02_create_schema_and_volumes | Schema and two volumes | raw_files, checkpoints |
| 03_first_delta_table | Create, insert, query | Alice, Bob |
| 04_batch_load | CSV to Bronze and Silver | 3 rows, $250 |
| 05_incremental_load | MERGE updates and inserts | 5 rows, $510 |
| 06_streaming_first_load | First JSON file via Auto Loader | 2 rows, $40 |
| 07_streaming_next_load | Second JSON file, same checkpoint | 3 rows, $75 |
| 08_reporting | SQL filters and Gold view | Market $280, Books $180, Coffee $50 |
| 09_optional_cleanup | Optional deletion | Not part of class; deletion disabled by default |

## 4. Important execution notes
- The schema `training_session01_beginner` is deliberately separate from the previous edition. Use a fresh schema for the first demonstration.
- Run 04 before 05; rerunning 04 overwrites the lab Bronze and Silver snapshot. Rerun 05 afterwards to restore the five rows.
- Run 06 before 07. JSON file creation cells are run-once; if the file already exists, skip its creation cell. Keep the checkpoint and table together. Never delete just the checkpoint or overwrite discovered files. After 07, rerunning 06 also sees three rows, not two. To start fresh, use the optional cleanup only after checking the dedicated schema contains nothing else, then restart at 02.
- The streaming notebook uses `availableNow=True`: it processes available files and stops. This is a triggered incremental streaming demo, not an always-on real-time service.
- If compute startup or quota delays the class, follow the instructor's demonstration. Account/CLI setup is recommended prework.

## 5. Reference guides
- [Instructor agenda](docs/instructor-guide.md)
- [Account, CLI and REST API](docs/account-and-api-setup.md)
- [Concepts and exercises](docs/concepts-and-exercises.md)
- `data/`: reference copies of the embedded sample files.

## Verification status
Python source syntax and sample totals checked locally; not executed in a live Databricks workspace. Instructor should dry-run before class.
