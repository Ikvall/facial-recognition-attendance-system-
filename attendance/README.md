# Student Attendance System

Refactored from Khepra's CustomTkinter attendance project. The interface, SQLite attendance, OpenCV Haar face detection, LBPH recognition, 30-image registration, admin reset/removal and optional MediaPipe face mesh are separated into modules.

## Setup

1. Create a virtual environment: `python -m venv .venv`.
2. Activate it, then run `pip install -r requirements.txt`.
3. Run `python main.py` from this directory.
4. To use Face Mesh, download the compatible MediaPipe `face_landmarker.task` model separately and place it at `models/face_landmarker.task` (create the folder if necessary).
5. The built-in OpenCV Haar cascade is used by default. Optionally set `HAAR_CASCADE` to a local XML file.

No student images, model files or database are included. They are stored under `data/` and excluded from Git.

## Structure

- `main.py`: starts services and GUI.
- `gui.py`: CustomTkinter screens, webcam display and admin actions.
- `database.py`: SQLite student records and attendance.
- `face_recognition.py`: Haar detection, LBPH prediction, unknown-face rejection.
- `face_training.py`: captures and trains on cropped grayscale face images.
- `registration.py`: validates input and coordinates enrolment.
- `face_mesh.py`: optional MediaPipe landmark display.
- `config.py`: relative paths, codes and adjustable recognition threshold.

## How to use

Open Registration, enter a new student's name and demo student code (`123` by default), then capture up to 30 varied face images. Press ESC to cancel. A minimum of 10 images is required. The trained model recognises students and updates attendance. Enter the demo admin username `teacher1` and admin code `903210` on the registration screen to open admin controls. These codes can be overridden through environment variables `STUDENT_CODE`, `ADMIN_NAME` and `ADMIN_CODE`.

## Important limitations

- **Prototype only, not a secure or production attendance system.** Shared codes do not authenticate students; facial recognition can misidentify people and is vulnerable to spoofing. Do not deploy for real attendance decisions without consent, privacy safeguards, independent verification, and proper authentication.
- The `60` LBPH distance cutoff is a starting point, **not a validated accuracy threshold**. Lower distances mean closer matches. Test registered and unknown faces separately.
- Capturing and MediaPipe use OpenCV windows and temporarily block the GUI. They should eventually be made asynchronous.
- Removing a student deletes face files before the database row; if a later step fails, partial removal is possible. Back up data before testing deletion.
- Old databases and training images from the original project are not automatically migrated. The new database starts under `data/`.
- The original code's hardcoded passwords are not copied into database rows. The legacy `password` column remains for compatibility but is not used for authentication.

## Before publishing

Test registration, recognition, unknown faces, attendance reset, deletion, camera release and Face Mesh on your own machine. Do not commit identifiable student data, photographs, trained models, or secrets. Add screenshots using consenting or synthetic demo data and record what was actually tested.
