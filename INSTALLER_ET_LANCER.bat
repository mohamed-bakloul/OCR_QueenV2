@echo off
chcp 65001 >nul
title OCR2 - Installation Complète
color 0B

echo.
echo ╔═══════════════════════════════════════════════════════╗
echo ║     OCR2 - Installation et Lancement Automatique     ║
echo ╚═══════════════════════════════════════════════════════╝
echo.

REM Activer l'environnement virtuel
if exist "venv\Scripts\activate.bat" (
    call venv\Scripts\activate.bat
) else (
    echo [ERREUR] Environnement virtuel non trouvé
    echo Exécutez d'abord: python -m venv venv
    pause
    exit /b 1
)

REM Vérifier si les dépendances sont installées
python -c "import torch" >nul 2>&1
if errorlevel 1 (
    echo [ÉTAPE 1/2] Installation des dépendances...
    echo.
    echo ⚠️  ATTENTION: Cette étape peut prendre 5-10 minutes
    echo    PyTorch est volumineux (~110 MB) et nécessite du temps
    echo    Ne fermez pas cette fenêtre!
    echo.
    echo Installation en cours, veuillez patienter...
    echo.
    
    python -m pip install --upgrade pip --quiet
    python -m pip install -r requirements.txt
    
    if errorlevel 1 (
        echo.
        echo [ERREUR] Échec de l'installation
        echo Vérifiez votre connexion Internet et réessayez
        pause
        exit /b 1
    )
    
    echo.
    echo [OK] Toutes les dépendances sont installées!
    echo.
) else (
    echo [OK] Dépendances déjà installées
    echo.
)

echo [ÉTAPE 2/2] Vérification de l'installation...
python test_setup.py
echo.

echo ═══════════════════════════════════════════════════════
echo   Démarrage de l'application...
echo   Ouvrez http://localhost:5000 dans votre navigateur
echo   Appuyez sur Ctrl+C pour arrêter
echo ═══════════════════════════════════════════════════════
echo.

REM Lancer l'application
python app.py


