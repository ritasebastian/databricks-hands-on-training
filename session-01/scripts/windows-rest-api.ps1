param([Parameter(Mandatory=$true)][string]$WorkspaceUrl)
$ErrorActionPreference = 'Stop'
# OAuth token lives only in process memory; never print it.
$auth = databricks auth token --profile training | ConvertFrom-Json
if ($LASTEXITCODE -ne 0 -or -not $auth.access_token) { throw 'OAuth login failed' }
$headers = @{ Authorization = "Bearer $($auth.access_token)" }
try {
  foreach ($endpoint in @('/api/2.0/preview/scim/v2/Me','/api/2.1/unity-catalog/catalogs','/api/2.0/sql/warehouses')) {
    Write-Host $endpoint
    Invoke-RestMethod -Method Get -Uri ($WorkspaceUrl.TrimEnd('/') + $endpoint) -Headers $headers | ConvertTo-Json -Depth 10
  }
} finally { Remove-Variable auth,headers -ErrorAction SilentlyContinue }
