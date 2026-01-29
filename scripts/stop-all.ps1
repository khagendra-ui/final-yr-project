# PowerShell script to stop backend and frontend processes (Windows)
# Usage: ./scripts/stop-all.ps1

docker-compose down --remove-orphans

# Kill any node processes started by dev server
Get-Process -Name node -ErrorAction SilentlyContinue | Stop-Process -Force -ErrorAction SilentlyContinue
Write-Output "Stopped docker services and frontend dev server processes (if any)."
