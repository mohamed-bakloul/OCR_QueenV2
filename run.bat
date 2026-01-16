@echo off
echo ========================================
echo Lancement OCR2
echo ========================================
echo.

REM Vérifier si l'environnement virtuel existe
if not exist "venv" (
    echo [ERREUR] Environnement virtuel non trouve
    echo Veuillez d'abord executer install_and_run.bat
    pause
    exit /b 1
)

REM Activer l'environnement virtuel
call venv\Scripts\activate.bat

REM Lancer l'application
echo Demarrage de l'application sur http://localhost:5000
echo Appuyez sur Ctrl+C pour arreter
echo.
python app.py

