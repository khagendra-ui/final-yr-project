# PowerShell script to start backend (docker-compose) and frontend dev server (Windows)
# Usage: Open PowerShell as Administrator and run: ./scripts/start-all.ps1

# Start docker services
docker-compose up -d --build

# Wait for backend to be available
Write-Output "Waiting for backend to respond on http://localhost:8001/docs..."
$maxAttempts = 20
$attempt = 0
while ($attempt -lt $maxAttempts) {
    try {
        $r = Invoke-WebRequest -Uri 'http://localhost:8001/docs' -UseBasicParsing -TimeoutSec 5 -ErrorAction Stop
        if ($r.StatusCode -eq 200) {
            Write-Output "Backend is up"
            break
        }
    } catch {
        Start-Sleep -Seconds 1
    }
    $attempt++
}

# Start frontend in a new cmd window with env var (so dev server picks it up)
$cmd = 'cmd /c "cd frontend && set "REACT_APP_BACKEND_URL=http://localhost:8001" && npm start"'
Start-Process -FilePath cmd -ArgumentList '/c', "cd frontend && set ""REACT_APP_BACKEND_URL=http://localhost:8001"" && npm start" -WindowStyle Normal
Write-Output "Frontend starting (it may take a moment to compile)."
