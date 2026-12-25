from pathlib import Path
import os


from pathlib import Path

#gets the directory containing config.py
BASE = Path(__file__).resolve().parent


DATA = BASE / "data"


FACES = DATA / "student_images"


MODEL = DATA / "face_trained.yml"

#student label mappings
LABELS = DATA / "2labels.npy"

FEATURES = DATA / "2features.npy"
#SQLite 
DB = DATA / "students.db"

CASCADE = BASE / "models" / "haar_face.xml"

#mediapipe facial landmark model
LANDMARKER = BASE / "models" / "face_landmarker.task"

#student and administrator settings

STUDENT_CODE = "123"
ADMIN_CODE = "903210"
ADMIN_NAME = "teacher1"

#facial recognition settings
THRESHOLD = 60.0
CAPTURE_COUNT = 30
