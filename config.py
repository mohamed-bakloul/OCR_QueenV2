"""
Configuration du projet OCR2 - Extraction de données depuis factures
"""

import os

# Configuration Flask
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'pdf', 'png', 'jpg', 'jpeg', 'gif', 'bmp'}
MAX_FILE_SIZE = 16 * 1024 * 1024  # 16 MB

# Configuration Qwen2-VL
QWEN_MODEL_NAME = "Qwen/Qwen2-VL-2B-Instruct"  # Modèle plus léger pour local
# Alternative: "Qwen/Qwen2-VL-7B-Instruct" pour plus de précision (nécessite plus de RAM)

# Configuration des chemins
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
UPLOAD_PATH = os.path.join(BASE_DIR, UPLOAD_FOLDER)

# Créer le dossier uploads s'il n'existe pas
os.makedirs(UPLOAD_PATH, exist_ok=True)

# Configuration du prompt pour Qwen2-VL
INVOICE_EXTRACTION_PROMPT = """Tu es un expert en extraction de données de factures.

Analyse cette facture et renvoie STRICTEMENT un JSON valide avec les champs suivants :
- societe : nom de l'entreprise émettrice de la facture
- date_facture : date d'émission de la facture (format JJ/MM/AAAA ou AAAA-MM-JJ)
- numero_client : numéro de client si visible
- numero_facture : numéro de facture
- mode_reglement : mode de paiement (ex: virement, chèque, carte, etc.)
- date_echeance : date d'échéance du paiement si visible
- total_ht : montant total HT (hors taxes)
- total_tva : montant de la TVA
- total_ttc : montant total TTC (toutes taxes comprises)

IMPORTANT : 
- Renvoie UNIQUEMENT le JSON, sans texte avant ou après
- Si une information est absente, utilise une chaîne vide ""
- Les montants doivent être au format numérique avec point décimal (ex: "1234.56")
- Format de réponse attendu : {"societe": "...", "date_facture": "...", ...}
"""

