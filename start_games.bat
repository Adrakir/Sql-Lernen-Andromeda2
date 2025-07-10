@echo off
echo ===================================================
echo    SQL Adventure Game Collection - Starter
echo ===================================================
echo.
echo Waehle eine Option:
echo.
echo 1. Hauptmenue starten (Port 3000)
echo 2. Spiel 1: Maja ^& Sophie - Erste Schritte (Port 5001)
echo 3. Spiel 2: Maja ^& Sophie - Hexe Wald (Port 5000) 
echo 4. Spiel 3: Mission Andromeda (Port 5002)
echo 5. Alle Server gleichzeitig starten
echo 6. Beenden
echo.
set /p choice="Gib deine Wahl ein (1-6): "

if "%choice%"=="1" goto hauptmenu
if "%choice%"=="2" goto spiel1
if "%choice%"=="3" goto spiel2
if "%choice%"=="4" goto spiel3
if "%choice%"=="5" goto alle
if "%choice%"=="6" goto ende

echo Ungueltige Eingabe!
pause
goto start

:hauptmenu
echo.
echo Starte Hauptmenue...
python main_menu.py
goto ende

:spiel1
echo.
echo Starte Spiel 1: Maja ^& Sophie - Erste Schritte...
cd spiel1_maja_sophie
python app_spiel1.py
cd ..
goto ende

:spiel2
echo.
echo Starte Spiel 2: Maja ^& Sophie - Hexe Wald...
cd spiel2_hexe_wald
python app_spiel2.py
cd ..
goto ende

:spiel3
echo.
echo Starte Spiel 3: Mission Andromeda...
python mission_andromeda.py
goto ende

:alle
echo.
echo Starte alle Server gleichzeitig...
echo HINWEIS: Oeffne separate Terminals fuer jeden Server!
echo.
start "Hauptmenue" cmd /k "python main_menu.py"
timeout /t 2 /nobreak >nul
start "Spiel 1" cmd /k "cd spiel1_maja_sophie && python app_spiel1.py"
timeout /t 2 /nobreak >nul
start "Spiel 2" cmd /k "cd spiel2_hexe_wald && python app_spiel2.py"
timeout /t 2 /nobreak >nul
start "Mission Andromeda" cmd /k "python mission_andromeda.py"
echo.
echo Alle Server gestartet!
echo Hauptmenue: http://localhost:3000
echo.
pause
goto ende

:ende
echo.
echo Auf Wiedersehen!
pause
