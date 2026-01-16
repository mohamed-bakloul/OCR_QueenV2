"""
Utilitaires pour la gestion des fichiers
"""

import os
import uuid
from werkzeug.utils import secure_filename
from typing import Optional
import logging

# Configuration du logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def allowed_file(filename: str, allowed_extensions: set) -> bool:
    """
    Vérifie si l'extension du fichier est autorisée
    
    Args:
        filename: Nom du fichier
        allowed_extensions: Ensemble des extensions autorisées
        
    Returns:
        True si l'extension est autorisée, False sinon
    """
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in allowed_extensions


def get_unique_filename(filename: str, upload_folder: str) -> str:
    """
    Génère un nom de fichier unique pour éviter les collisions
    
    Args:
        filename: Nom de fichier original
        upload_folder: Dossier d'upload
        
    Returns:
        Chemin complet vers un fichier unique
    """
    # Sécuriser le nom de fichier
    safe_name = secure_filename(filename)
    
    # Générer un identifiant unique
    unique_id = str(uuid.uuid4())[:8]
    
    # Extraire l'extension
    name, ext = os.path.splitext(safe_name)
    
    # Créer le nouveau nom
    new_filename = f"{name}_{unique_id}{ext}"
    
    return os.path.join(upload_folder, new_filename)


def ensure_directory(path: str):
    """
    S'assure qu'un répertoire existe, le crée si nécessaire
    
    Args:
        path: Chemin du répertoire
    """
    os.makedirs(path, exist_ok=True)


def cleanup_file(file_path: str):
    """
    Supprime un fichier s'il existe
    
    Args:
        file_path: Chemin vers le fichier à supprimer
    """
    try:
        if os.path.exists(file_path):
            os.remove(file_path)
            logger.info(f"Fichier supprimé : {file_path}")
    except Exception as e:
        logger.warning(f"Impossible de supprimer le fichier {file_path} : {e}")


def get_file_size(file_path: str) -> int:
    """
    Obtient la taille d'un fichier en octets
    
    Args:
        file_path: Chemin vers le fichier
        
    Returns:
        Taille en octets
    """
    return os.path.getsize(file_path)

