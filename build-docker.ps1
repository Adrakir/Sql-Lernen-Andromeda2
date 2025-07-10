# SQL Adventure Game - Docker Build PowerShell Script

Write-Host "`n========================================" -ForegroundColor Cyan
Write-Host " SQL Adventure Game - Docker Build" -ForegroundColor Cyan
Write-Host "========================================`n" -ForegroundColor Cyan

Write-Host "[1/4] Building Docker Image..." -ForegroundColor Yellow
try {
    docker build -t sql-adventure-game .
    if ($LASTEXITCODE -ne 0) { throw "Docker build failed" }
    Write-Host "✅ Docker image built successfully!" -ForegroundColor Green
} catch {
    Write-Host "❌ ERROR: $_" -ForegroundColor Red
    Read-Host "Press Enter to exit"
    exit 1
}

Write-Host "`n[2/4] Stopping existing container (if running)..." -ForegroundColor Yellow
docker stop sql-adventure-game 2>$null
docker rm sql-adventure-game 2>$null
Write-Host "✅ Old container removed!" -ForegroundColor Green

Write-Host "`n[3/4] Starting new container..." -ForegroundColor Yellow
try {
    docker run -d --name sql-adventure-game -p 5000:5000 sql-adventure-game
    if ($LASTEXITCODE -ne 0) { throw "Failed to start container" }
    Write-Host "✅ Container started successfully!" -ForegroundColor Green
} catch {
    Write-Host "❌ ERROR: $_" -ForegroundColor Red
    Read-Host "Press Enter to exit"
    exit 1
}

Write-Host "`n[4/4] Checking container status..." -ForegroundColor Yellow
Start-Sleep 3
$containerStatus = docker ps --filter "name=sql-adventure-game" --format "table {{.Names}}\t{{.Status}}\t{{.Ports}}"

Write-Host "`n========================================" -ForegroundColor Green
Write-Host " SUCCESS! Game is running!" -ForegroundColor Green
Write-Host "========================================`n" -ForegroundColor Green

Write-Host "Container Status:" -ForegroundColor Cyan
Write-Host $containerStatus

Write-Host "`n🎮 Game URL: " -NoNewline -ForegroundColor White
Write-Host "http://localhost:5000" -ForegroundColor Yellow

Write-Host "`n📋 Useful Commands:" -ForegroundColor Cyan
Write-Host "  Stop:    docker stop sql-adventure-game" -ForegroundColor White
Write-Host "  Logs:    docker logs sql-adventure-game" -ForegroundColor White
Write-Host "  Remove:  docker rm sql-adventure-game" -ForegroundColor White
Write-Host "  Restart: docker restart sql-adventure-game" -ForegroundColor White

Write-Host "`n🌐 Opening game in browser..." -ForegroundColor Yellow
Start-Process "http://localhost:5000"

Read-Host "`nPress Enter to exit"
