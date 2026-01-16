@echo off
echo ========================================
echo Installation OCR2 - Setup automatique
echo ========================================
echo.

REM Vérifier Python
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERREUR] Python n'est pas installe ou pas dans le PATH
    echo Veuillez installer Python depuis https://www.python.org/
    pause
    exit /b 1
)

echo [OK] Python detecte
python --version

echo.
echo ========================================
echo Etape 1: Installation de Poppler
echo ========================================
echo.

REM Vérifier si Poppler est déjà installé
pdftoppm -h >nul 2>&1
if not errorlevel 1 (
    echo [OK] Poppler est deja installe
    goto :install_python
)

echo Installation de Poppler...
echo Option 1: Téléchargement manuel recommandé
echo.
echo Veuillez télécharger Poppler depuis:
echo https://github.com/oschwartz10612/poppler-windows/releases/
echo.
echo Ou installer Chocolatey puis relancer ce script
echo.
set /p install_poppler="Voulez-vous installer Chocolatey maintenant? (o/n): "
if /i "%install_poppler%"=="o" (
    echo Installation de Chocolatey...
    powershell -NoProfile -ExecutionPolicy Bypass -Command "Set-ExecutionPolicy Bypass -Scope Process -Force; [System.Net.ServicePointManager]::SecurityProtocol = [System.Net.ServicePointManager]::SecurityProtocol -bor 3072; iex ((New-Object System.Net.WebClient).DownloadString('https://community.chocolatey.org/install.ps1'))"
    if errorlevel 1 (
        echo [ERREUR] Echec de l'installation de Chocolatey
        echo Veuillez installer Poppler manuellement
        pause
        exit /b 1
    )
    echo [OK] Chocolatey installe
    echo Installation de Poppler via Chocolatey...
    choco install poppler -y
    if errorlevel 1 (
        echo [ERREUR] Echec de l'installation de Poppler
        echo Veuillez installer Poppler manuellement
        pause
        exit /b 1
    )
    echo [OK] Poppler installe
) else (
    echo.
    echo Veuillez installer Poppler manuellement:
    echo 1. Télécharger depuis: https://github.com/oschwartz10612/poppler-windows/releases/
    echo 2. Extraire l'archive
    echo 3. Ajouter le dossier bin au PATH
    echo.
    pause
)

:install_python
echo.
echo ========================================
echo Etape 2: Installation des dependances Python
echo ========================================
echo.

REM Créer environnement virtuel s'il n'existe pas
if not exist "venv" (
    echo Creation de l'environnement virtuel...
    python -m venv venv
    if errorlevel 1 (
        echo [ERREUR] Echec de la creation de l'environnement virtuel
        pause
        exit /b 1
    )
    echo [OK] Environnement virtuel cree
)

REM Activer l'environnement virtuel
echo Activation de l'environnement virtuel...
call venv\Scripts\activate.bat

REM Mettre à jour pip
echo Mise a jour de pip...
python -m pip install --upgrade pip

REM Installer les dépendances
echo Installation des dependances (cela peut prendre plusieurs minutes)...
pip install -r requirements.txt
if errorlevel 1 (
    echo [ERREUR] Echec de l'installation des dependances
    pause
    exit /b 1
)

echo.
echo [OK] Toutes les dependances sont installees
echo.
echo ========================================
echo Etape 3: Lancement de l'application
echo ========================================
echo.
echo L'application va demarrer sur http://localhost:5000
echo Appuyez sur Ctrl+C pour arreter le serveur
echo.
pause

REM Lancer l'application
python app.py

