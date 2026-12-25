from pathlib import Path
import os


from pathlib import Path

# Gets the directory containing config.py
BASE = Path(__file__).resolve().parent

# Folder for storing application data
DATA = BASE / "data"

# Folder containing student facial images
FACES = DATA / "student_images"

# Trained facial recognition model
MODEL = DATA / "face_trained.yml"

# File containing student label mappings
LABELS = DATA / "2labels.npy"

FEATURES = DATA / "2features.npy"
# SQLite student database
DB = DATA / "students.db"

# Haar Cascade face detection file
CASCADE = BASE / "models" / "haar_face.xml"

# MediaPipe facial landmark model
LANDMARKER = BASE / "models" / "face_landmarker.task"

# Student and administrator settings
# These are demonstration codes, not secure authentication
STUDENT_CODE = "123"
ADMIN_CODE = "903210"
ADMIN_NAME = "teacher1"

# Facial recognition settings
THRESHOLD = 60.0
CAPTURE_COUNT = 30