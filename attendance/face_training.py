import json
import time
import cv2
import numpy as np
from config import FACES, MODEL, LABELS, CAPTURE_COUNT, FEATURES


class FaceTrainer:
    def __init__(self, recognition):
        self.recognition = recognition

    def capture(self, name, camera):
        """Capture varied face crops; ESC cancels. Uses a separate OpenCV preview."""
        folder = FACES / name
        folder.mkdir(parents=True, exist_ok=True)

        saved = 0
        last = 0.0
        try:
            while saved < CAPTURE_COUNT:
                ok, frame = camera.read()
                if not ok:
                    raise RuntimeError('webcam stopped responding.')

                
                gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
                faces = self.recognition.detect(gray)

                if len(faces) == 1 and time.monotonic() - last >= 0.3:
                    (x, y, w, h) = faces[0]
                    crop = cv2.resize(gray[y:y+h, x:x+w], (160, 160))

                    if cv2.imwrite(str(folder / f'{saved:03d}.jpg'), crop):
                        saved += 1
                        last = time.monotonic()

                cv2.putText(frame, f'Captured {saved}/{CAPTURE_COUNT} - ESC to cancel', (12, 30),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.65, (0, 255, 0), 2)
                cv2.imshow('Capture faces', frame)
                if cv2.waitKey(1) & 0xFF == 27:
                    break
        finally:
            cv2.destroyWindow('Capture faces')
        return saved

    def train(self):
     features, labels = [], []
     mapping = {} # dictionary 

     for name in sorted(p.name for p in FACES.iterdir() if p.is_dir()):
        images = []

        for path in sorted((FACES / name).glob('*.jpg')):
            img = cv2.imread(str(path), cv2.IMREAD_GRAYSCALE)

            if img is not None:
                images.append(cv2.resize(img, (160, 160)))

        if not images:
            continue

        student_id = len(mapping)
        mapping[student_id] = name

        features.extend(images)
        labels.extend([student_id] * len(images))

     if not features:
        raise RuntimeError("No face images found for training.")

     features = np.array(features, dtype=np.uint8)
     labels = np.array(labels, dtype=np.int32)

     recognizer = cv2.face.LBPHFaceRecognizer_create()
     recognizer.train(features, labels)
     recognizer.save(str(MODEL))

     np.save(FEATURES, features)
     np.save(LABELS, mapping)
     

     self.recognition.reload()

     return len(features)