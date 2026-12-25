# facial-recognition-attendance-system
A python desktop application that uses LBPH facial recognition to identify registered students and manage attendance records. 
I developed this project os that I could explore a range of python modules further as well as improve my understanding of database management and OOP.

## Features
- student registeration
- facial image capture using a webcam
- face detection using Haar Cascades + LBPH facial recognition
- Automatic attendance updates for recognised students
- SQLite database for storing student information
- interface for managing student records
- attendance display showing registered students and their status {1 - registered, 0 - not marked for attendance}
- Face mesh visualisation using MediaPipe

| File | Description |
|------|-------------|
| `main.py` | starts the application |
| `gui.py` | handles the graphical interface |
| `database.py` | manages student records and attendance |
| `registration.py` | handles student registration |
| `face_training.py` | captures facial images and trains the recognition model |
| `face_recognition.py` | detects and recognises faces |
| `face_mesh.py` | handles MediaPipe facial landmarks |
| `config.py` | stores file paths and application settings |

## How it works
### 1 - student registeration
unregistered students enter their full name and the registeration code for the class into the registeration interface. The application checks whether the student is already registered in the database and verifys if the code is correct. New students would be captured through fac
### 2 - Image capture
The application captures up to 30 facial images for each student and these images are comverted into grayscale and saved for training. 
### 3 - model training
The captured facial images are used to train the LBPH recognition model and then its saved along with the student label mappings for future recognition.
### 4 - facial recognition
Haar Cascade detects faces through the webcam whilst LBPH identifies the registered students and updates their attendance in the SQLite database when the recognition conditions are met. 
## What I Learned
Through developing this project I gained experience with:
- OOP
- seperating application functionality into classes 
- managing file paths
- training and saving facial recognition models
- connecting a graphical interface to a database
## Limitations
- facial recognition accuracy depends on lighting and quality of training images
- LBPH may produce incorrect predictions when faces have similar features
- Application requires a webcam
- I used basic registeration and admin access controls so its not reliable in terms of security
## Future Improvements
- improve recognition accuracy
- expand automated testing
- improve security


