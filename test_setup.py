"""
Script de test pour vérifier l'installation et la configuration
"""

import sys

def test_imports():
    """Teste l'importation de tous les modules requis"""
    print("🔍 Vérification des imports...")
    
    try:
        import torch
        print(f"✅ PyTorch {torch.__version__}")
    except ImportError:
        print("❌ PyTorch non installé")
        return False
    
    try:
        import transformers
        print(f"✅ Transformers {transformers.__version__}")
    except ImportError:
        print("❌ Transformers non installé")
        return False
    
    try:
        from PIL import Image
        print("✅ Pillow (PIL)")
    except ImportError:
        print("❌ Pillow non installé")
        return False
    
    try:
        from pdf2image import convert_from_path
        print("✅ pdf2image")
    except ImportError:
        print("❌ pdf2image non installé")
        return False
    
    try:
        import flask
        print(f"✅ Flask {flask.__version__}")
    except ImportError:
        print("❌ Flask non installé")
        return False
    
    try:
        from transformers import Qwen2VLForConditionalGeneration, AutoProcessor
        print("✅ Qwen2-VL (transformers)")
    except ImportError:
        print("❌ Qwen2-VL non disponible dans transformers")
        return False
    
    return True


def test_poppler():
    """Teste la présence de Poppler"""
    print("\n🔍 Vérification de Poppler...")
    
    try:
        import os
        import platform
        import shutil
        from pdf2image import convert_from_path
        
        # Utiliser la même logique que pdf_converter.py
        if platform.system() == 'Windows':
            common_paths = [
                r"C:\Program Files\poppler\Library\bin",
                r"C:\Program Files (x86)\poppler\Library\bin",
                r"C:\poppler\Library\bin",
                r"C:\poppler\bin",
                os.path.join(os.path.expanduser("~"), "poppler", "Library", "bin"),
                os.path.join(os.path.expanduser("~"), "poppler", "bin"),
            ]
            
            found = False
            for path in common_paths:
                if os.path.exists(path):
                    pdftoppm_path = os.path.join(path, "pdftoppm.exe")
                    if os.path.exists(pdftoppm_path):
                        print(f"✅ Poppler trouvé à : {path}")
                        found = True
                        break
            
            if not found:
                if shutil.which("pdftoppm") or shutil.which("pdftoppm.exe"):
                    print("✅ Poppler trouvé dans le PATH")
                    found = True
            
            if not found:
                print("❌ Poppler non trouvé")
                print("   Installez Poppler avec: install_poppler_windows.ps1")
                print("   Ou téléchargez depuis: https://github.com/oschwartz10612/poppler-windows/releases/")
                return False
            
            return True
        else:
            # Sur Linux/Mac, vérifier si pdftoppm est dans le PATH
            if shutil.which("pdftoppm"):
                print("✅ Poppler trouvé dans le PATH")
                return True
            else:
                print("❌ Poppler non trouvé dans le PATH")
                print("   Installez Poppler avec votre gestionnaire de paquets")
                return False
                
    except Exception as e:
        print(f"❌ Erreur lors de la vérification Poppler : {e}")
        return False


def test_cuda():
    """Teste la disponibilité de CUDA"""
    print("\n🔍 Vérification de CUDA...")
    
    try:
        import torch
        if torch.cuda.is_available():
            print(f"✅ CUDA disponible - GPU: {torch.cuda.get_device_name(0)}")
            print(f"   Mémoire GPU: {torch.cuda.get_device_properties(0).total_memory / 1024**3:.2f} GB")
        else:
            print("⚠️  CUDA non disponible - Le modèle utilisera le CPU (plus lent)")
        return True
    except Exception as e:
        print(f"❌ Erreur lors de la vérification CUDA : {e}")
        return False


def test_project_structure():
    """Teste la structure du projet"""
    print("\n🔍 Vérification de la structure du projet...")
    
    import os
    
    required_files = [
        'app.py',
        'config.py',
        'requirements.txt',
        'ai/qwen_analyzer.py',
        'ocr/pdf_converter.py',
        'utils/file_utils.py',
        'utils/json_formatter.py',
        'templates/index.html',
        'static/styles.css'
    ]
    
    all_present = True
    for file in required_files:
        if os.path.exists(file):
            print(f"✅ {file}")
        else:
            print(f"❌ {file} manquant")
            all_present = False
    
    return all_present


def main():
    """Fonction principale"""
    print("=" * 60)
    print("🧪 Test de configuration OCR2")
    print("=" * 60)
    
    results = []
    
    results.append(("Imports", test_imports()))
    results.append(("Poppler", test_poppler()))
    results.append(("CUDA", test_cuda()))
    results.append(("Structure", test_project_structure()))
    
    print("\n" + "=" * 60)
    print("📊 Résumé")
    print("=" * 60)
    
    all_ok = True
    for name, result in results:
        status = "✅" if result else "❌"
        print(f"{status} {name}")
        if not result:
            all_ok = False
    
    print("\n" + "=" * 60)
    if all_ok:
        print("✅ Tous les tests sont passés !")
        print("🚀 Vous pouvez lancer l'application avec : python app.py")
    else:
        print("⚠️  Certains tests ont échoué")
        print("📖 Consultez INSTALLATION.md pour plus d'informations")
    print("=" * 60)
    
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main())

