# Instructor guide
## Before class
Send repository ZIP/link and ask attendees to install CLI and register. Instructor should execute all notebooks on their own Free Edition account once, then clean up and replay. Keep screenshots or saved outputs as fallback. Check quota and notebook startup.

| Minutes | Demonstration | Checkpoint |
|---|---|---|
| 0–5 | Spark, Delta, Unity Catalog, lakehouse | Explain file vs table |
| 5–12 | Sign up, workspace, first SQL | current_user/current_catalog |
| 12–22 | Mac/Windows CLI, OAuth, REST GET | catalogs JSON |
| 22–32 | 01 schema, volumes, basic SQL | 2 demo rows |
| 32–40 | 02 CSV batch, raw and silver, gold | 3 rows; total 250 |
| 40–48 | 03 MERGE update/insert | 5 rows; total 510 |
| 48–57 | 04 Auto Loader, new file, checkpoint | 2 → 3 → 3 |
| 57–60 | 05 validation and Q&A | assertions pass |

If setup overruns, show raw REST and streaming on instructor workspace and let students replay afterward. No guarantee that provisioning or compute starts within these timings. Do not run cleanup during the session unless students explicitly want to reset.

Ask: What changes when a file arrives? Why is MERGE preferable to appending updates? What happens if a checkpoint is reused? Explain that streaming demo is a separate raw branch and not an automated Silver pipeline. Production near-real-time needs continuously running ingestion or frequent scheduling, plus monitoring, deduplication and failure recovery. Free Edition quotas make continuous jobs unsuitable for this lab.
