import webview
import threading
import os
import sys
import time
import socket

# Ajouter le dossier du projet au path
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BASE_DIR)

# Configurer Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'employee_management.settings')

# Importer Django après la configuration
import django
django.setup()

from django.core.management import call_command
from django.core.wsgi import get_wsgi_application

# Variables globales
DJANGO_PORT = 8000
DJANGO_URL = f'http://127.0.0.1:{DJANGO_PORT}'
django_thread = None

def is_port_in_use(port):
    """Vérifie si un port est déjà utilisé"""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        return s.connect_ex(('127.0.0.1', port)) == 0

def find_free_port(start_port=8000, max_attempts=10):
    """Trouve un port libre"""
    for port in range(start_port, start_port + max_attempts):
        if not is_port_in_use(port):
            return port
    return None

def start_django_server():
    """Démarre le serveur Django"""
    global DJANGO_PORT, DJANGO_URL
    
    print('🚀 Démarrage du serveur Django...')
    
    # Trouver un port libre
    free_port = find_free_port(DJANGO_PORT)
    if free_port:
        DJANGO_PORT = free_port
        DJANGO_URL = f'http://127.0.0.1:{DJANGO_PORT}'
        print(f'✅ Port {DJANGO_PORT} sélectionné')
    else:
        print('❌ Aucun port disponible!')
        return
    
    try:
        # Démarrer Django
        call_command('runserver', f'127.0.0.1:{DJANGO_PORT}', '--noreload', '--insecure')
    except Exception as e:
        print(f'❌ Erreur Django: {e}')

def wait_for_django(max_attempts=30):
    """Attend que Django soit prêt"""
    import urllib.request
    
    print('⏳ Attente du démarrage de Django...')
    for i in range(max_attempts):
        try:
            urllib.request.urlopen(DJANGO_URL, timeout=1)
            print('✅ Django est prêt!')
            return True
        except:
            print(f'   Tentative {i+1}/{max_attempts}...')
            time.sleep(1)
    
    print('❌ Django n\'a pas démarré!')
    return False

class API:
    """API JavaScript pour l'interface"""
    
    def get_app_info(self):
        """Retourne les informations de l'application"""
        return {
            'name': 'Gestion des Employés',
            'version': '1.0.0',
            'django_url': DJANGO_URL
        }
    
    def quit_app(self):
        """Ferme l'application"""
        webview.windows[0].destroy()

def on_loaded():
    """Appelé quand la fenêtre est chargée"""
    print('✅ Application chargée!')

def on_closing():
    """Appelé quand la fenêtre se ferme"""
    print('👋 Fermeture de l\'application...')
    # Django s'arrêtera automatiquement avec le daemon thread

def main():
    """Fonction principale"""
    global django_thread
    
    print('=' * 50)
    print('   GESTION DES EMPLOYÉS - DESKTOP')
    print('=' * 50)
    
    # Démarrer Django dans un thread séparé
    django_thread = threading.Thread(target=start_django_server, daemon=True)
    django_thread.start()
    
    # Attendre que Django soit prêt
    if not wait_for_django():
        print('❌ Impossible de démarrer l\'application!')
        return
    
    # Créer la fenêtre
    print('🪟 Création de la fenêtre...')
    window = webview.create_window(
        title='Gestion des Employés',
        url=DJANGO_URL,
        width=1400,
        height=900,
        resizable=True,
        fullscreen=False,
        min_size=(1000, 700),
        js_api=API()
    )
    
    # Événements
    window.events.loaded += on_loaded
    window.events.closing += on_closing
    
    # Démarrer l'interface
    print('🎉 Lancement de l\'application!')
    webview.start(debug=False)  # Mettre debug=True pour voir les erreurs
    
    print('✅ Application fermée.')

if __name__ == '__main__':
    main()
