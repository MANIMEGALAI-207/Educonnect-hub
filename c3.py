# Make sure this is in app.py
import os

# Get absolute path
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Static folder should be configured correctly
app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = os.path.join(BASE_DIR, 'static/uploads')
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024

# Create upload folders
os.makedirs(os.path.join(BASE_DIR, 'static/uploads/submissions'), exist_ok=True)