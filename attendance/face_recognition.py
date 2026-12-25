
import cv2
from config import CASCADE, MODEL, LABELS, THRESHOLD, FEATURES
import numpy as np

class FaceRecognition:
    def __init__(self):
        cascade_path = str(CASCADE)
        self.detector = cv2.CascadeClassifier(cascade_path)
        if self.detector.empty():
            raise RuntimeError('Could not load the haar cascade: ' + cascade_path)
        
        if not hasattr(cv2, 'face'):
            raise RuntimeError('install opencv-contrib-python for LBPH recognition.')
       
        self.recognizer = cv2.face.LBPHFaceRecognizer_create()
        self.mapping = {}
        self.reload()

    def reload(self):
        self.mapping = {}
        if MODEL.exists() and LABELS.exists():
            self.recognizer.read(str(MODEL))
            self.mapping = np.load(LABELS, allow_pickle=True).item()


    def detect(self, gray):
        return self.detector.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(80, 80))

    def annotate(self, frame, db):
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        changed = False
        for (x, y, w, h) in self.detect(gray):
            name = 'Unknown'
            
            if self.mapping:
                label, confidence = self.recognizer.predict(gray[y:y+h, x:x+w])
                candidate = self.mapping.get(label)

                if candidate and confidence < THRESHOLD and db.exists(candidate):
                    name = candidate
                    changed = db.mark_present(name) or changed

            color = (70, 180, 70) if name != 'Unknown' else (40, 40, 220)

            cv2.rectangle(frame, (x, y), (x+w, y+h), color, 2)
            cv2.putText(frame, name, (x, max(20, y-8)), cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2)
       
        return frame, changed
