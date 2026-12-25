from config import DATA, FACES, DB
from database import StudentDatabase
from face_recognition import FaceRecognition
from face_training import FaceTrainer
from registration import StudentRegistration
from gui import AttendanceSystemGUI


def main():
    DATA.mkdir(exist_ok=True)
    FACES.mkdir(exist_ok=True)
    db = StudentDatabase(DB)
    recognition = FaceRecognition()
    trainer = FaceTrainer(recognition)
    registration = StudentRegistration(db, trainer)
    AttendanceSystemGUI(db, recognition, trainer, registration).run()


if __name__ == '__main__':
    main()
