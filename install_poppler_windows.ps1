# Script PowerShell pour installer Poppler sur Windows
# Alternative si Chocolatey n'est pas disponible

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Installation de Poppler pour Windows" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# URL de téléchargement Poppler
$popplerUrl = "https://github.com/oschwartz10612/poppler-windows/releases/download/v23.11.0-0/Release-23.11.0-0.zip"
$downloadPath = "$env:TEMP\poppler.zip"
$extractPath = "$env:ProgramFiles\poppler"

Write-Host "Option 1: Installation automatique (nécessite des droits administrateur)" -ForegroundColor Yellow
Write-Host "Option 2: Téléchargement manuel" -ForegroundColor Yellow
Write-Host ""

$choice = Read-Host "Choisissez une option (1 ou 2)"

if ($choice -eq "1") {
    Write-Host ""
    Write-Host "Téléchargement de Poppler..." -ForegroundColor Green
    
    try {
        # Télécharger Poppler
        Invoke-WebRequest -Uri $popplerUrl -OutFile $downloadPath -UseBasicParsing
        
        # Créer le dossier d'extraction
        if (-not (Test-Path $extractPath)) {
            New-Item -ItemType Directory -Path $extractPath -Force | Out-Null
        }
        
        # Extraire l'archive
        Write-Host "Extraction de l'archive..." -ForegroundColor Green
        Expand-Archive -Path $downloadPath -DestinationPath $extractPath -Force
        
        # Ajouter au PATH
        $binPath = Join-Path $extractPath "Library\bin"
        $currentPath = [Environment]::GetEnvironmentVariable("Path", "Machine")
        
        if ($currentPath -notlike "*$binPath*") {
            Write-Host "Ajout de Poppler au PATH système..." -ForegroundColor Green
            [Environment]::SetEnvironmentVariable("Path", "$currentPath;$binPath", "Machine")
            $env:Path += ";$binPath"
        }
        
        Write-Host ""
        Write-Host "[OK] Poppler installé avec succès!" -ForegroundColor Green
        Write-Host "Le dossier bin a été ajouté au PATH." -ForegroundColor Green
        Write-Host ""
        Write-Host "IMPORTANT: Vous devez redémarrer votre terminal pour que les changements prennent effet." -ForegroundColor Yellow
        
    } catch {
        Write-Host ""
        Write-Host "[ERREUR] Échec de l'installation automatique: $_" -ForegroundColor Red
        Write-Host ""
        Write-Host "Veuillez installer Poppler manuellement:" -ForegroundColor Yellow
        Write-Host "1. Télécharger depuis: https://github.com/oschwartz10612/poppler-windows/releases/" -ForegroundColor Yellow
        Write-Host "2. Extraire l'archive dans C:\Program Files\poppler" -ForegroundColor Yellow
        Write-Host "3. Ajouter C:\Program Files\poppler\Library\bin au PATH système" -ForegroundColor Yellow
    }
    
    # Nettoyer
    if (Test-Path $downloadPath) {
        Remove-Item $downloadPath -Force
    }
    
} else {
    Write-Host ""
    Write-Host "Installation manuelle:" -ForegroundColor Yellow
    Write-Host "1. Télécharger Poppler depuis:" -ForegroundColor Yellow
    Write-Host "   https://github.com/oschwartz10612/poppler-windows/releases/" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "2. Extraire l'archive (par exemple dans C:\Program Files\poppler)" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "3. Ajouter le dossier 'bin' ou 'Library\bin' au PATH système:" -ForegroundColor Yellow
    Write-Host "   - Ouvrir 'Variables d'environnement' dans Windows" -ForegroundColor Yellow
    Write-Host "   - Modifier la variable PATH" -ForegroundColor Yellow
    Write-Host "   - Ajouter le chemin vers le dossier bin" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "4. Redémarrer votre terminal" -ForegroundColor Yellow
}

Write-Host ""
Write-Host "Appuyez sur une touche pour continuer..."
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")

