@echo off
echo.
echo ========================================
echo  SQL Adventure Game - Docker Build
echo ========================================
echo.

echo [1/4] Building Docker Image...
docker build -t sql-adventure-game .

if %ERRORLEVEL% neq 0 (
    echo ERROR: Docker build failed!
    pause
    exit /b 1
)

echo.
echo [2/4] Stopping existing container (if running)...
docker stop sql-adventure-game 2>nul
docker rm sql-adventure-game 2>nul

echo.
echo [3/4] Starting new container...
docker run -d --name sql-adventure-game -p 5000:5000 sql-adventure-game

if %ERRORLEVEL% neq 0 (
    echo ERROR: Failed to start container!
    pause
    exit /b 1
)

echo.
echo [4/4] Checking container status...
timeout /t 3 /nobreak >nul
docker ps | findstr sql-adventure-game

echo.
echo ========================================
echo  SUCCESS! Game is running!
echo ========================================
echo.
echo  Game URL: http://localhost:5000
echo  Container: sql-adventure-game
echo.
echo  Commands:
echo    Stop:    docker stop sql-adventure-game
echo    Logs:    docker logs sql-adventure-game
echo    Remove:  docker rm sql-adventure-game
echo.
pause
