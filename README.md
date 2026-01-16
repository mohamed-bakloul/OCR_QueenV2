# 📄 OCR2 - Extraction de données depuis factures

Projet Python complet pour extraire automatiquement les données structurées depuis des factures (PDF ou images) en utilisant **Qwen2-VL** comme moteur d'analyse visuelle.

## 🎯 Fonctionnalités

- ✅ Upload de factures (PDF, PNG, JPG, etc.)
- ✅ Conversion automatique PDF → Image
- ✅ Analyse visuelle avec Qwen2-VL (modèle local)
- ✅ Extraction structurée des données en JSON
- ✅ Interface web moderne et intuitive (Flask)

## 📋 Données extraites

Le système extrait les champs suivants depuis chaque facture :

```json
{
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
```

## 🚀 Installation

### Prérequis

- Python 3.8 ou supérieur
- pip (gestionnaire de paquets Python)
- Poppler (pour la conversion PDF) - voir ci-dessous

### 1. Installation de Poppler (pour PDF)

#### Windows
1. Télécharger Poppler depuis : https://github.com/oschwartz10612/poppler-windows/releases/
2. Extraire l'archive
3. Ajouter le dossier `bin` au PATH système, ou :
   - Installer via Chocolatey : `choco install poppler`
   - Installer via conda : `conda install -c conda-forge poppler`

#### Linux (Ubuntu/Debian)
```bash
sudo apt-get update
sudo apt-get install poppler-utils
```

#### macOS
```bash
brew install poppler
```

### 2. Installation des dépendances Python

```bash
# Cloner ou télécharger le projet
cd ocr2

# Créer un environnement virtuel (recommandé)
python -m venv venv

# Activer l'environnement virtuel
# Windows:
venv\Scripts\activate
# Linux/macOS:
source venv/bin/activate

# Installer les dépendances
pip install -r requirements.txt
```

### 3. Installation de Qwen2-VL

Le modèle Qwen2-VL sera téléchargé automatiquement depuis HuggingFace lors du premier lancement. 

**Note importante :** Le téléchargement peut prendre du temps et nécessite plusieurs Go d'espace disque :
- Qwen2-VL-2B-Instruct : ~4-5 Go (recommandé pour débuter)
- Qwen2-VL-7B-Instruct : ~14-15 Go (plus précis mais plus lourd)

Le modèle par défaut est `Qwen/Qwen2-VL-2B-Instruct`. Vous pouvez le changer dans `config.py`.

### 4. Configuration (optionnel)

Modifier `config.py` si nécessaire :
- Modèle Qwen2-VL à utiliser
- Taille maximale des fichiers
- Dossier d'upload

## 🏃 Lancement de l'application

### 1. Démarrer le serveur Flask

```bash
# Depuis le dossier racine du projet
python app.py
```

L'application sera accessible à l'adresse : **http://localhost:5000**

### 2. Utilisation

1. Ouvrir votre navigateur et aller sur `http://localhost:5000`
2. Cliquer sur "Choisir un fichier" et sélectionner une facture (PDF ou image)
3. Cliquer sur "Analyser la facture"
4. Attendre l'analyse (peut prendre quelques secondes, surtout au premier lancement)
5. Consulter les résultats affichés et le JSON généré

## 📁 Structure du projet

```
ocr2/
│── app.py                 # Application Flask principale
│── config.py              # Configuration du projet
│── requirements.txt       # Dépendances Python
│── README.md             # Ce fichier
│
├── ai/
│   └── qwen_analyzer.py  # Module d'analyse Qwen2-VL
│
├── ocr/
│   └── pdf_converter.py  # Conversion PDF → Image
│
├── utils/
│   ├── file_utils.py     # Utilitaires fichiers
│   └── json_formatter.py # Formatage JSON
│
├── templates/
│   └── index.html        # Interface web
│
├── static/
│   └── styles.css        # Styles CSS
│
└── uploads/              # Dossier temporaire (créé automatiquement)
```

## 🔧 Dépannage

### Erreur : "poppler not found"
- Vérifier que Poppler est installé et dans le PATH
- Sur Windows, vous pouvez spécifier le chemin dans le code si nécessaire

### Erreur : "CUDA out of memory"
- Le modèle est trop lourd pour votre GPU
- Utiliser le modèle 2B au lieu du 7B
- Ou forcer l'utilisation du CPU dans `ai/qwen_analyzer.py`

### Erreur : "Model not found"
- Vérifier votre connexion Internet (premier téléchargement)
- Vérifier que vous avez assez d'espace disque
- Le téléchargement peut prendre du temps

### L'application est lente
- Le premier chargement du modèle prend du temps (normal)
- Les requêtes suivantes seront plus rapides
- Utiliser un GPU accélère considérablement

## 📝 Notes techniques

- **Modèle par défaut** : Qwen2-VL-2B-Instruct (plus léger, suffisant pour la plupart des cas)
- **Résolution PDF** : 300 DPI (configurable dans `ocr/pdf_converter.py`)
- **Taille max fichier** : 16 MB (configurable dans `config.py`)
- **Format de sortie** : JSON structuré

## 🎨 Personnalisation

### Changer le modèle Qwen2-VL

Dans `config.py` :
```python
QWEN_MODEL_NAME = "Qwen/Qwen2-VL-7B-Instruct"  # Modèle plus précis
```

### Modifier le prompt d'extraction

Dans `config.py`, modifier `INVOICE_EXTRACTION_PROMPT` pour ajuster les instructions données au modèle.

### Ajouter des champs

1. Modifier `INVOICE_EXTRACTION_PROMPT` dans `config.py`
2. Ajouter le champ dans `ai/qwen_analyzer.py` (méthode `_validate_and_format`)
3. Mettre à jour `templates/index.html` pour afficher le nouveau champ

## 📄 Licence

Ce projet est fourni à titre éducatif et de démonstration.

## 🤝 Contribution

Les contributions sont les bienvenues ! N'hésitez pas à ouvrir une issue ou une pull request.

---

**Développé avec ❤️ en utilisant Qwen2-VL, Flask et Python**

