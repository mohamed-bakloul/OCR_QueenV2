"""
Module de conversion PDF vers image
Convertit la première page d'un PDF en image PNG pour traitement OCR
"""

import os
import platform
from typing import Optional
from pdf2image import convert_from_path
from PIL import Image
import logging

# Configuration du logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def find_poppler_path() -> Optional[str]:
    """
    Trouve le chemin vers Poppler sur Windows
    
    Returns:
        Chemin vers le dossier bin de Poppler, ou None si non trouvé
    """
    if platform.system() != 'Windows':
        return None
    
    # Chemins communs où Poppler peut être installé
    base_paths = [
        r"C:\Program Files\poppler",
        r"C:\Program Files (x86)\poppler",
        r"C:\poppler",
        os.path.join(os.path.expanduser("~"), "poppler"),
    ]
    
    # Vérifier chaque chemin de base
    for base_path in base_paths:
        if not os.path.exists(base_path):
            continue
        
        # Chercher pdftoppm.exe récursivement dans le dossier poppler
        # Il peut être dans Library\bin ou dans un sous-dossier versionné comme poppler-XX.XX.XX\Library\bin
        for root, dirs, files in os.walk(base_path):
            if "pdftoppm.exe" in files:
                bin_path = root
                logger.info(f"Poppler trouvé à : {bin_path}")
                return bin_path
    
    # Vérifier si Poppler est dans le PATH
    import shutil
    if shutil.which("pdftoppm") or shutil.which("pdftoppm.exe"):
        logger.info("Poppler trouvé dans le PATH")
        return None  # None signifie utiliser le PATH
    
    logger.warning("Poppler non trouvé dans les emplacements communs")
    return None


def pdf_to_image(pdf_path: str, output_path: Optional[str] = None, dpi: int = 300) -> str:
    """
    Convertit la première page d'un PDF en image PNG
    
    Args:
        pdf_path: Chemin vers le fichier PDF
        output_path: Chemin de sortie (optionnel, généré automatiquement si None)
        dpi: Résolution de l'image (par défaut 300 DPI pour une bonne qualité OCR)
        
    Returns:
        Chemin vers l'image générée
        
    Raises:
        FileNotFoundError: Si le PDF n'existe pas
        Exception: En cas d'erreur de conversion
    """
    if not os.path.exists(pdf_path):
        raise FileNotFoundError(f"Le fichier PDF n'existe pas : {pdf_path}")
    
    try:
        logger.info(f"Conversion du PDF en image : {pdf_path}")
        
        # Trouver le chemin vers Poppler si nécessaire
        poppler_path = find_poppler_path()
        
        # Convertir la première page du PDF en image
        # poppler_path peut être nécessaire sur Windows
        convert_kwargs = {
            'dpi': dpi,
            'first_page': 1,
            'last_page': 1,
            'fmt': 'png'
        }
        
        # Ajouter poppler_path seulement si trouvé (None signifie utiliser PATH)
        if poppler_path:
            convert_kwargs['poppler_path'] = poppler_path
        
        images = convert_from_path(pdf_path, **convert_kwargs)
        
        if not images:
            raise Exception("Aucune image générée depuis le PDF")
        
        # Récupérer la première (et seule) image
        image = images[0]
        
        # Générer le chemin de sortie si non fourni
        if output_path is None:
            base_name = os.path.splitext(os.path.basename(pdf_path))[0]
            output_dir = os.path.dirname(pdf_path)
            output_path = os.path.join(output_dir, f"{base_name}_converted.png")
        
        # Sauvegarder l'image
        image.save(output_path, 'PNG')
        logger.info(f"Image sauvegardée : {output_path}")
        
        return output_path
        
    except Exception as e:
        error_msg = str(e)
        logger.error(f"Erreur lors de la conversion PDF : {error_msg}")
        
        # Vérifier si c'est une erreur liée à Poppler
        if "poppler" in error_msg.lower() or "page count" in error_msg.lower():
            poppler_path = find_poppler_path()
            if poppler_path is None:
                raise Exception(
                    "Poppler n'est pas installé ou n'est pas dans le PATH.\n"
                    "Pour installer Poppler sur Windows:\n"
                    "1. Exécutez le script: install_poppler_windows.ps1\n"
                    "2. Ou téléchargez depuis: https://github.com/oschwartz10612/poppler-windows/releases/\n"
                    "3. Extrayez dans C:\\Program Files\\poppler\n"
                    "4. Ajoutez C:\\Program Files\\poppler\\Library\\bin au PATH système"
                )
        
        raise


def is_pdf_file(file_path: str) -> bool:
    """
    Vérifie si un fichier est un PDF
    
    Args:
        file_path: Chemin vers le fichier
        
    Returns:
        True si c'est un PDF, False sinon
    """
    return file_path.lower().endswith('.pdf')


def convert_to_image(file_path: str, output_path: Optional[str] = None) -> str:
    """
    Convertit un fichier (PDF ou image) en image PNG
    Si c'est déjà une image, la convertit en PNG si nécessaire
    Si c'est un PDF, convertit la première page
    
    Args:
        file_path: Chemin vers le fichier
        output_path: Chemin de sortie (optionnel)
        
    Returns:
        Chemin vers l'image PNG
    """
    if is_pdf_file(file_path):
        # C'est un PDF, convertir en image
        return pdf_to_image(file_path, output_path)
    else:
        # C'est déjà une image, convertir en PNG si nécessaire
        try:
            image = Image.open(file_path)
            if image.format != 'PNG':
                # Générer le chemin de sortie
                if output_path is None:
                    base_name = os.path.splitext(os.path.basename(file_path))[0]
                    output_dir = os.path.dirname(file_path)
                    output_path = os.path.join(output_dir, f"{base_name}_converted.png")
                
                # Convertir en RGB si nécessaire (pour PNG)
                if image.mode != 'RGB':
                    image = image.convert('RGB')
                
                image.save(output_path, 'PNG')
                logger.info(f"Image convertie en PNG : {output_path}")
                return output_path
            else:
                # Déjà en PNG, retourner le chemin original
                return file_path
        except Exception as e:
            logger.error(f"Erreur lors de la conversion d'image : {e}")
            raise

