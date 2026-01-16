"""
Utilitaires pour le formatage et la validation JSON
"""

import json
from typing import Dict, Any
import logging

# Configuration du logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def format_json_response(data: Dict[str, Any], indent: int = 2) -> str:
    """
    Formate un dictionnaire Python en JSON lisible
    
    Args:
        data: Dictionnaire Python
        indent: Nombre d'espaces pour l'indentation
        
    Returns:
        Chaîne JSON formatée
    """
    try:
        return json.dumps(data, indent=indent, ensure_ascii=False)
    except Exception as e:
        logger.error(f"Erreur lors du formatage JSON : {e}")
        return json.dumps({"error": "Erreur de formatage"}, indent=indent)


def validate_invoice_data(data: Dict[str, Any]) -> Dict[str, str]:
    """
    Valide et nettoie les données de facture
    
    Args:
        data: Dictionnaire de données brutes
        
    Returns:
        Dictionnaire validé avec tous les champs requis
    """
    # Champs requis
    required_fields = [
        "societe", "date_facture", "numero_client", "numero_facture",
        "mode_reglement", "date_echeance", "total_ht", "total_tva", "total_ttc"
    ]
    
    result = {}
    
    for field in required_fields:
        value = data.get(field, "")
        # Convertir en string et nettoyer
        if value is None:
            value = ""
        else:
            value = str(value).strip()
        result[field] = value
    
    return result


def clean_json_string(json_str: str) -> Dict[str, Any]:
    """
    Nettoie et parse une chaîne JSON
    
    Args:
        json_str: Chaîne JSON potentiellement malformée
        
    Returns:
        Dictionnaire Python
    """
    try:
        # Essayer de parser directement
        return json.loads(json_str)
    except json.JSONDecodeError:
        # Essayer de nettoyer
        cleaned = json_str.strip()
        # Enlever les markdown code blocks si présents
        if cleaned.startswith("```json"):
            cleaned = cleaned[7:]
        if cleaned.startswith("```"):
            cleaned = cleaned[3:]
        if cleaned.endswith("```"):
            cleaned = cleaned[:-3]
        cleaned = cleaned.strip()
        
        try:
            return json.loads(cleaned)
        except:
            logger.warning("Impossible de parser le JSON")
            return {}

