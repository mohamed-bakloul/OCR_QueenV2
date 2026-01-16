"""
Application Flask principale pour l'extraction de données de factures
"""

import os
from flask import Flask, request, render_template, jsonify, send_from_directory
from werkzeug.utils import secure_filename
import logging

from config import (
    UPLOAD_FOLDER, ALLOWED_EXTENSIONS, MAX_FILE_SIZE,
    QWEN_MODEL_NAME, INVOICE_EXTRACTION_PROMPT, UPLOAD_PATH
)
from ai.qwen_analyzer import analyze_invoice
from ocr.pdf_converter import convert_to_image, is_pdf_file
from utils.file_utils import (
    allowed_file, get_unique_filename, ensure_directory,
    cleanup_file, get_file_size
)
from utils.json_formatter import format_json_response, validate_invoice_data

# Configuration du logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialisation de Flask
app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = UPLOAD_PATH
app.config['MAX_CONTENT_LENGTH'] = MAX_FILE_SIZE

# S'assurer que le dossier upload existe
ensure_directory(UPLOAD_PATH)


@app.route('/')
def index():
    """
    Page d'accueil avec formulaire d'upload
    """
    return render_template('index.html')


@app.route('/extract', methods=['POST'])
def extract_invoice_data():
    """
    Endpoint pour extraire les données d'une facture
    
    Reçoit un fichier (PDF ou image), le convertit si nécessaire,
    l'analyse avec Qwen2-VL et retourne les données structurées
    """
    try:
        # Vérifier qu'un fichier a été envoyé
        if 'file' not in request.files:
            return jsonify({
                'success': False,
                'error': 'Aucun fichier fourni'
            }), 400
        
        file = request.files['file']
        
        # Vérifier que le fichier a un nom
        if file.filename == '':
            return jsonify({
                'success': False,
                'error': 'Aucun fichier sélectionné'
            }), 400
        
        # Vérifier l'extension
        if not allowed_file(file.filename, ALLOWED_EXTENSIONS):
            return jsonify({
                'success': False,
                'error': f'Type de fichier non autorisé. Extensions acceptées : {", ".join(ALLOWED_EXTENSIONS)}'
            }), 400
        
        # Sauvegarder le fichier uploadé
        filename = get_unique_filename(file.filename, UPLOAD_PATH)
        file.save(filename)
        logger.info(f"Fichier sauvegardé : {filename}")
        
        # Vérifier la taille
        if get_file_size(filename) > MAX_FILE_SIZE:
            cleanup_file(filename)
            return jsonify({
                'success': False,
                'error': f'Fichier trop volumineux. Taille maximale : {MAX_FILE_SIZE / 1024 / 1024} MB'
            }), 400
        
        # Convertir en image si nécessaire
        try:
            if is_pdf_file(filename):
                logger.info("Conversion PDF en image...")
                image_path = convert_to_image(filename)
                # Supprimer le PDF original après conversion
                cleanup_file(filename)
            else:
                # C'est déjà une image, la convertir en PNG si nécessaire
                image_path = convert_to_image(filename)
                # Supprimer l'original si une conversion a été faite
                if image_path != filename:
                    cleanup_file(filename)
        except Exception as e:
            cleanup_file(filename)
            logger.error(f"Erreur lors de la conversion : {e}")
            return jsonify({
                'success': False,
                'error': f'Erreur lors de la conversion du fichier : {str(e)}'
            }), 500
        
        # Analyser l'image avec Qwen2-VL
        try:
            logger.info("Analyse de la facture avec Qwen2-VL...")
            result = analyze_invoice(
                image_path=image_path,
                prompt=INVOICE_EXTRACTION_PROMPT,
                model_name=QWEN_MODEL_NAME
            )
            
            # Valider les données
            validated_result = validate_invoice_data(result)
            
            # Nettoyer le fichier image temporaire
            cleanup_file(image_path)
            
            # Retourner le résultat
            return jsonify({
                'success': True,
                'data': validated_result,
                'json': format_json_response(validated_result)
            })
            
        except Exception as e:
            cleanup_file(image_path)
            logger.error(f"Erreur lors de l'analyse : {e}")
            return jsonify({
                'success': False,
                'error': f'Erreur lors de l\'analyse de la facture : {str(e)}'
            }), 500
        
    except Exception as e:
        logger.error(f"Erreur générale : {e}")
        return jsonify({
            'success': False,
            'error': f'Erreur serveur : {str(e)}'
        }), 500


@app.errorhandler(413)
def request_entity_too_large(error):
    """
    Gestionnaire d'erreur pour les fichiers trop volumineux
    """
    return jsonify({
        'success': False,
        'error': f'Fichier trop volumineux. Taille maximale : {MAX_FILE_SIZE / 1024 / 1024} MB'
    }), 413


if __name__ == '__main__':
    logger.info("Démarrage de l'application Flask...")
    logger.info(f"Dossier d'upload : {UPLOAD_PATH}")
    logger.info(f"Modèle Qwen2-VL : {QWEN_MODEL_NAME}")
    
    # Lancer l'application
    app.run(debug=True, host='0.0.0.0', port=5000)

