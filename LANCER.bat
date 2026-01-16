@echo off
chcp 65001 >nul
title OCR2 - Installation et Lancement
color 0A

echo.
echo ╔═══════════════════════════════════════════════════════╗
echo ║         OCR2 - Installation et Lancement             ║
echo ╚═══════════════════════════════════════════════════════╝
echo.

REM Vérifier Python
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERREUR] Python n'est pas installé
    echo Installez Python depuis: https://www.python.org/
    pause
    exit /b 1
)

echo [ÉTAPE 1/3] Vérification de Python...
python --version
echo.

REM Créer environnement virtuel si nécessaire
if not exist "venv" (
    echo [ÉTAPE 2/3] Création de l'environnement virtuel...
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
call venv\Scripts\activate.bat

REM Vérifier si les dépendances sont installées
pip show flask >nul 2>&1
if errorlevel 1 (
    echo [ÉTAPE 3/3] Installation des dépendances...
    echo (Cela peut prendre 5-10 minutes, soyez patient...)
    echo.
    python -m pip install --upgrade pip --quiet
    pip install -r requirements.txt
    if errorlevel 1 (
        echo.
        echo [ERREUR] Échec de l'installation
        pause
        exit /b 1
    )
    echo.
    echo [OK] Toutes les dépendances sont installées
    echo.
) else (
    echo [OK] Dépendances déjà installées
    echo.
)

echo ═══════════════════════════════════════════════════════
echo   L'application va démarrer sur http://localhost:5000
echo   Appuyez sur Ctrl+C pour arrêter le serveur
echo ═══════════════════════════════════════════════════════
echo.

REM Lancer l'application
python app.py

