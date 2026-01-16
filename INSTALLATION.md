# 🚀 Guide d'installation rapide - OCR2

## Installation en 5 étapes

### Étape 1 : Installer Poppler (pour PDF)

**Windows :**
- Option 1 (Recommandé) : Via Chocolatey
  ```powershell
  choco install poppler
  ```
- Option 2 : Télécharger depuis https://github.com/oschwartz10612/poppler-windows/releases/
  - Extraire et ajouter `bin` au PATH

**Linux (Ubuntu/Debian) :**
```bash
sudo apt-get update && sudo apt-get install poppler-utils
```

**macOS :**
```bash
brew install poppler
```

### Étape 2 : Créer l'environnement virtuel

```bash
python -m venv venv

# Activer l'environnement
# Windows:
venv\Scripts\activate
# Linux/macOS:
source venv/bin/activate
```

### Étape 3 : Installer les dépendances Python

```bash
pip install -r requirements.txt
```

**Note :** Cette étape peut prendre plusieurs minutes car elle installe PyTorch et les dépendances ML.

### Étape 4 : Vérifier l'installation

```bash
python -c "import torch; print('PyTorch:', torch.__version__)"
python -c "import transformers; print('Transformers:', transformers.__version__)"
python -c "from pdf2image import convert_from_path; print('pdf2image: OK')"
```

### Étape 5 : Lancer l'application

```bash
python app.py
```

Ouvrir votre navigateur sur : **http://localhost:5000**

## ⚠️ Première utilisation

Lors de la première analyse, le modèle Qwen2-VL sera téléchargé automatiquement depuis HuggingFace :
- **Taille** : ~4-5 Go pour Qwen2-VL-2B-Instruct
- **Temps** : 10-30 minutes selon votre connexion
- **Stockage** : Le modèle est sauvegardé dans le cache HuggingFace

## 🔧 Problèmes courants

### "poppler not found"
- Vérifier que Poppler est installé : `pdftoppm -h` (doit afficher l'aide)
- Ajouter Poppler au PATH système

### "CUDA out of memory"
- Le modèle utilise trop de mémoire GPU
- Solution : Utiliser le modèle 2B ou forcer le CPU (modifier `ai/qwen_analyzer.py`)

### "Model download failed"
- Vérifier votre connexion Internet
- Le téléchargement peut être interrompu, relancer simplement

### L'application ne démarre pas
- Vérifier que le port 5000 n'est pas utilisé
- Modifier le port dans `app.py` : `app.run(port=5001)`

## 📦 Espace disque requis

- **Minimum** : 10 Go (modèle 2B)
- **Recommandé** : 20 Go (modèle 7B + cache)

## ✅ Vérification finale

Une fois tout installé, vous devriez pouvoir :
1. Accéder à http://localhost:5000
2. Uploader une facture (PDF ou image)
3. Voir les données extraites en JSON

---

**Besoin d'aide ?** Consultez le README.md pour plus de détails.

