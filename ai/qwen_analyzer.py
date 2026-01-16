"""
Module d'analyse de factures utilisant Qwen2-VL
Ce module charge le modèle Qwen2-VL et extrait les données structurées des factures
"""

import json
import re
from typing import Dict, Optional
from PIL import Image
import torch
from transformers import Qwen2VLForConditionalGeneration, AutoProcessor
import logging

# Configuration du logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class QwenInvoiceAnalyzer:
    """
    Classe pour analyser les factures avec Qwen2-VL
    """
    
    def __init__(self, model_name: str = "Qwen/Qwen2-VL-2B-Instruct"):
        """
        Initialise le modèle Qwen2-VL
        
        Args:
            model_name: Nom du modèle HuggingFace à utiliser
        """
        self.model_name = model_name
        self.model = None
        self.processor = None
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        logger.info(f"Initialisation du modèle Qwen2-VL sur {self.device}")
        
    def load_model(self):
        """
        Charge le modèle et le processeur Qwen2-VL
        Cette méthode peut prendre du temps au premier appel
        """
        try:
            if self.model is None:
                logger.info(f"Chargement du modèle {self.model_name}...")
                self.processor = AutoProcessor.from_pretrained(self.model_name)
                self.model = Qwen2VLForConditionalGeneration.from_pretrained(
                    self.model_name,
                    torch_dtype=torch.float16 if self.device == "cuda" else torch.float32,
                    device_map="auto" if self.device == "cuda" else None
                )
                if self.device == "cpu":
                    self.model = self.model.to(self.device)
                self.model.eval()
                logger.info("Modèle chargé avec succès")
        except Exception as e:
            logger.error(f"Erreur lors du chargement du modèle : {e}")
            raise
    
    def analyze_invoice(self, image_path: str, prompt: str) -> Dict[str, str]:
        """
        Analyse une facture et extrait les données structurées
        
        Args:
            image_path: Chemin vers l'image de la facture
            prompt: Prompt à envoyer au modèle
            
        Returns:
            Dictionnaire Python contenant les données extraites
        """
        # Charger le modèle si ce n'est pas déjà fait
        if self.model is None:
            self.load_model()
        
        try:
            # Charger l'image
            image = Image.open(image_path).convert("RGB")
            logger.info(f"Image chargée : {image_path}")
            
            # Préparer les messages pour le modèle
            messages = [
                {
                    "role": "user",
                    "content": [
                        {"type": "image", "image": image},
                        {"type": "text", "text": prompt}
                    ]
                }
            ]
            
            # Préparer l'input
            # Utiliser apply_chat_template pour formater les messages
            text = self.processor.apply_chat_template(
                messages, 
                tokenize=False, 
                add_generation_prompt=True
            )
            
            # Traiter les informations visuelles
            image_inputs, video_inputs = self.processor.process_vision_info(messages)
            
            # Préparer les inputs pour le modèle
            inputs = self.processor(
                text=[text],
                images=image_inputs,
                videos=video_inputs,
                padding=True,
                return_tensors="pt"
            )
            
            # Déplacer les inputs sur le bon device
            inputs = {k: v.to(self.device) if isinstance(v, torch.Tensor) else v 
                     for k, v in inputs.items()}
            
            # Générer la réponse
            logger.info("Génération de la réponse avec Qwen2-VL...")
            with torch.no_grad():
                generated_ids = self.model.generate(
                    **inputs,
                    max_new_tokens=512,
                    do_sample=False
                )
            
            # Décoder la réponse
            # Extraire uniquement les nouveaux tokens générés
            input_length = inputs.input_ids.shape[1]
            generated_ids_trimmed = generated_ids[:, input_length:]
            
            # Décoder les tokens générés
            output_text = self.processor.batch_decode(
                generated_ids_trimmed,
                skip_special_tokens=True,
                clean_up_tokenization_spaces=False
            )[0]
            
            logger.info(f"Réponse brute du modèle : {output_text[:200]}...")
            
            # Extraire et nettoyer le JSON
            cleaned_json = self._extract_json(output_text)
            
            # Valider et formater le résultat
            result = self._validate_and_format(cleaned_json)
            
            return result
            
        except Exception as e:
            logger.error(f"Erreur lors de l'analyse : {e}")
            # Retourner un dictionnaire vide en cas d'erreur
            return self._get_empty_result()
    
    def _extract_json(self, text: str) -> Optional[Dict]:
        """
        Extrait le JSON de la réponse du modèle
        
        Args:
            text: Texte brut de la réponse
            
        Returns:
            Dictionnaire Python ou None
        """
        # Chercher un bloc JSON dans le texte
        # Pattern pour trouver du JSON entre accolades
        json_pattern = r'\{[^{}]*(?:\{[^{}]*\}[^{}]*)*\}'
        matches = re.findall(json_pattern, text, re.DOTALL)
        
        if matches:
            # Prendre le plus long match (probablement le JSON complet)
            json_str = max(matches, key=len)
            try:
                return json.loads(json_str)
            except json.JSONDecodeError:
                logger.warning("JSON invalide trouvé, tentative de nettoyage...")
                # Essayer de nettoyer le JSON
                json_str = json_str.replace("'", '"')  # Remplacer les simples quotes
                try:
                    return json.loads(json_str)
                except:
                    pass
        
        # Si aucun JSON trouvé, essayer de parser tout le texte
        try:
            return json.loads(text.strip())
        except:
            pass
        
        return None
    
    def _validate_and_format(self, data: Optional[Dict]) -> Dict[str, str]:
        """
        Valide et formate les données extraites
        
        Args:
            data: Dictionnaire de données brutes
            
        Returns:
            Dictionnaire formaté avec tous les champs requis
        """
        # Champs requis
        required_fields = [
            "societe", "date_facture", "numero_client", "numero_facture",
            "mode_reglement", "date_echeance", "total_ht", "total_tva", "total_ttc"
        ]
        
        result = {}
        
        if data:
            for field in required_fields:
                # Récupérer la valeur ou chaîne vide
                value = data.get(field, "")
                # Convertir en string si nécessaire
                if value is None:
                    value = ""
                else:
                    value = str(value).strip()
                result[field] = value
        else:
            # Si aucune donnée, retourner un dictionnaire vide
            result = {field: "" for field in required_fields}
        
        return result
    
    def _get_empty_result(self) -> Dict[str, str]:
        """
        Retourne un dictionnaire vide avec tous les champs requis
        
        Returns:
            Dictionnaire avec champs vides
        """
        return {
            "societe": "",
            "date_facture": "",
            "numero_client": "",
            "numero_facture": "",
            "mode_reglement": "",
            "date_echeance": "",
            "total_ht": "",
            "total_tva": "",
            "total_ttc": ""
        }


# Instance globale pour éviter de recharger le modèle à chaque requête
_analyzer_instance = None


def get_analyzer(model_name: str = "Qwen/Qwen2-VL-2B-Instruct") -> QwenInvoiceAnalyzer:
    """
    Fonction utilitaire pour obtenir une instance singleton de l'analyseur
    
    Args:
        model_name: Nom du modèle à utiliser
        
    Returns:
        Instance de QwenInvoiceAnalyzer
    """
    global _analyzer_instance
    if _analyzer_instance is None:
        _analyzer_instance = QwenInvoiceAnalyzer(model_name)
    return _analyzer_instance


def analyze_invoice(image_path: str, prompt: str, model_name: str = "Qwen/Qwen2-VL-2B-Instruct") -> Dict[str, str]:
    """
    Fonction principale pour analyser une facture
    
    Args:
        image_path: Chemin vers l'image de la facture
        prompt: Prompt à envoyer au modèle
        model_name: Nom du modèle à utiliser
        
    Returns:
        Dictionnaire Python contenant les données extraites
    """
    analyzer = get_analyzer(model_name)
    return analyzer.analyze_invoice(image_path, prompt)

