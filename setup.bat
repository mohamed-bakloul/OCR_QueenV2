@echo off
chcp 65001 >nul
echo ========================================
echo   Installation et Lancement OCR2
echo ========================================
echo.

REM Vérifier Python
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERREUR] Python n'est pas installé
    echo Installez Python depuis: https://www.python.org/
    pause
    exit /b 1
)

echo [OK] Python détecté
python --version
echo.

REM Créer environnement virtuel
if not exist "venv" (
    echo Création de l'environnement virtuel...
    python -m venv venv
    if errorlevel 1 (
        echo [ERREUR] Échec de la création de l'environnement
        pause
        exit /b 1
    )
    echo [OK] Environnement virtuel créé
    echo.
)

REM Activer l'environnement
echo Activation de l'environnement virtuel...
call venv\Scripts\activate.bat

REM Mettre à jour pip
echo Mise à jour de pip...
python -m pip install --upgrade pip --quiet

REM Installer les dépendances
echo.
echo Installation des dépendances Python...
echo (Cela peut prendre 5-10 minutes, soyez patient...)
echo.
pip install -r requirements.txt
if errorlevel 1 (
    echo.
    echo [ERREUR] Échec de l'installation des dépendances
    pause
    exit /b 1
)

echo.
echo ========================================
echo   Installation terminée avec succès!
echo ========================================
echo.
echo NOTE: Poppler est nécessaire pour les PDF
echo Si vous n'avez pas Poppler, vous pouvez:
echo   1. Exécuter: install_poppler_windows.ps1
echo   2. Ou télécharger depuis:
echo      https://github.com/oschwartz10612/poppler-windows/releases/
echo.
echo L'application va démarrer...
echo Ouvrez http://localhost:5000 dans votre navigateur
echo Appuyez sur Ctrl+C pour arrêter
echo.
pause

REM Lancer l'application
python app.py

