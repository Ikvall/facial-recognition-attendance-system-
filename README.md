# Facial Recognition Attendance System

A Python desktop application that uses LBPH facial recognition to identify registered students and manage attendance records. I developed this project so that I could explore a range of Python modules further, as well as improve my understanding of database management and OOP.

## Features

- Student registration
- Facial image capture using a webcam
- Face detection using Haar Cascades + LBPH facial recognition
- Automatic attendance updates for recognised students
- SQLite database for storing student information
- Interface for managing student records
- Attendance display showing registered students and their status (1 - registered, 0 - not marked for attendance)
- Face mesh visualisation using MediaPipe

## Project Structure

| File | Description |
|------|-------------|
| `main.py` | Starts the application |
| `gui.py` | Handles the graphical interface |
| `database.py` | Manages student records and attendance |
| `registration.py` | Handles student registration |
| `face_training.py` | Captures facial images and trains the recognition model |
| `face_recognition.py` | Detects and recognises faces |
| `face_mesh.py` | Handles MediaPipe facial landmarks |
| `config.py` | Stores file paths and application settings |

## How It Works

### 1 - Student Registration

Unregistered students enter their full name and the registration code for the class into the registration interface. The application checks whether the student is already registered in the database and verifies if the code is correct. New students' facial images are then captured using the webcam.

### 2 - Image Capture

The application captures up to 30 facial images for each student, and these images are converted into grayscale and saved for training.

### 3 - Model Training

The captured facial images are used to train the LBPH recognition model, and then it's saved along with the student label mappings for future recognition.

### 4 - Facial Recognition

Haar Cascade detects faces through the webcam, whilst LBPH identifies the registered students and updates their attendance in the SQLite database when the recognition conditions are met.

## What I Learned

Through developing this project, I gained experience with:

- OOP
- Separating application functionality into classes
- Managing file paths
- Training and saving facial recognition models
- Connecting a graphical interface to a database

## Limitations

- Facial recognition accuracy depends on lighting and the quality of training images.
- LBPH may produce incorrect predictions when faces have similar features.
- The application requires a webcam.
- I used basic registration and admin access controls, so it's not reliable in terms of security.

## Future Improvements

- Improve recognition accuracy
- Expand automated testing
- Improve security

