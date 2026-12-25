import cv2
from config import LANDMARKER


def show_face_mesh():
    if not LANDMARKER.exists():
        raise FileNotFoundError(f'Place face_landmarker.task at {LANDMARKER}')
    import mediapipe as mp
    from mediapipe.tasks.python.vision import FaceLandmarksConnections
    options = mp.tasks.vision.FaceLandmarkerOptions(
        base_options=mp.tasks.BaseOptions(model_asset_path=str(LANDMARKER)),
        running_mode=mp.tasks.vision.RunningMode.IMAGE, num_faces=1)
    camera = cv2.VideoCapture(0)
    if not camera.isOpened():
        raise RuntimeError('Could not open webcam.')
    try:
        with mp.tasks.vision.FaceLandmarker.create_from_options(options) as landmarker:
            while True:
                ok, frame = camera.read()

                
                if not ok:
                    break
                rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                result = landmarker.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb))
                height, width = frame.shape[:2]



                for face in result.face_landmarks:


                    for edge in FaceLandmarksConnections.FACE_LANDMARKS_TESSELATION:
                        p, q = face[edge.start], face[edge.end]
                        cv2.line(frame, (int(p.x*width), int(p.y*height)),
                                 (int(q.x*width), int(q.y*height)), (0, 255, 0), 1)
                cv2.imshow('Face Mesh - press Q to close', frame)
                if cv2.waitKey(1) & 0xFF == ord('q'):
                    break
    finally:
        camera.release()
        cv2.destroyAllWindows()
