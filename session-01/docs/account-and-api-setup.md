# Account and API setup
1. Sign up at https://www.databricks.com/learn/free-edition (not paid trial). Verify email and open workspace. Free Edition is intended for individual learning and quota-limited; do not use company production data.
2. Explore Workspace, Catalog, SQL Editor, Jobs & Pipelines. Copy your workspace origin, e.g. `https://your-workspace.cloud.databricks.com` (no path, query or trailing slash).
3. Mac Terminal (Homebrew from https://brew.sh/):
```bash
brew tap databricks/tap
brew install databricks
databricks version
```
Windows PowerShell (restart after installation):
```powershell
winget install Databricks.DatabricksCLI
databricks version
```
4. Both platforms (replace placeholder with workspace origin):
```sh
databricks auth login --host https://YOUR-WORKSPACE-URL --profile training
databricks auth profiles
databricks current-user me --profile training
databricks catalogs list --profile training
databricks api get /api/2.1/unity-catalog/catalogs --profile training
databricks warehouses list --profile training
```
5. Raw REST calls: from session-01 run `bash scripts/mac-rest-api.sh https://YOUR-WORKSPACE-URL` or `powershell -File scripts/windows-rest-api.ps1 -WorkspaceUrl https://YOUR-WORKSPACE-URL` (or run `./scripts/windows-rest-api.ps1 -WorkspaceUrl ...` in PowerShell). If execution policy prevents running scripts, paste the commands into your terminal rather than weakening security settings. Mac needs Python 3 for JSON parsing. The script uses short-lived OAuth tokens, never prints or stores them. Do not enable shell tracing.
6. Optional file upload after notebook 02: from session-01, replace CATALOG with your writable workspace catalog:
```sh
databricks fs cp data/transactions_batch.csv dbfs:/Volumes/CATALOG/training_session01_beginner/raw_files/manual_upload.csv --profile training
databricks fs ls dbfs:/Volumes/CATALOG/training_session01_beginner/raw_files --profile training
```
The manual file is separate from the notebook inputs. For UI upload use Catalog → catalog → schema → raw_files → Upload.

## Troubleshooting
- CLI not found: restart terminal; check PATH and version. Use modern CLI, not legacy pip package.
- 401: log in again, verify profile and host match. 403: check access to catalog/API; do not bypass permissions.
- Catalog errors: inspect `SHOW CATALOGS` and choose your writable workspace catalog in every notebook’s USE CATALOG cell. If schema creation is denied, ask the instructor; don't change shared permissions.
- Compute quota/startup: switch to instructor demonstration and resume when available.
- OAuth browser unavailable: use UI notebooks for the lab rather than sharing credentials.

## Official references
- https://docs.databricks.com/aws/en/getting-started/free-edition
- https://docs.databricks.com/aws/en/getting-started/free-edition-limitations
- https://docs.databricks.com/aws/en/dev-tools/cli/install
- https://docs.databricks.com/aws/en/dev-tools/cli/authentication
- https://docs.databricks.com/api/workspace/
- https://docs.databricks.com/aws/en/compute/serverless/streaming
- https://docs.databricks.com/aws/en/structured-streaming/triggers

CLI setup is optional for the notebook lab. If login fails, continue with the UI and revisit the API exercise later.
