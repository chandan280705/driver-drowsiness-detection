import cv2
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision
import numpy as np
import time
import threading
import pygame
import os
from math import hypot
import smtplib
from email.message import EmailMessage

# ================= CONFIG =================
EAR_THRESHOLD = 0.23
CONSECUTIVE_FRAMES = 20

SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 465
EMAIL_USER = "your email"
EMAIL_APP_PASSWORD = "app password"
ALERT_RECIPIENTS = ["senders email"]

SNAPSHOT_FOLDER = "snapshots"
os.makedirs(SNAPSHOT_FOLDER, exist_ok=True)

MODEL_PATH = 'face_landmarker.task'

R_EYE = [33, 160, 158, 133, 153, 144]
L_EYE = [362, 385, 387, 263, 373, 380]

pygame.init()
pygame.mixer.init()

# ================= FUNCTIONS =================

def eye_aspect_ratio(landmarks, eye_indices, w, h):
    coords = []
    for idx in eye_indices:
        lm = landmarks[idx]
        coords.append((lm.x * w, lm.y * h))  # keep float

    p1, p2, p3, p4, p5, p6 = coords

    v1 = hypot(p2[0]-p6[0], p2[1]-p6[1])
    v2 = hypot(p3[0]-p5[0], p3[1]-p5[1])
    h_dist = hypot(p1[0]-p4[0], p1[1]-p4[1])

    if h_dist == 0:
        return 0, coords

    ear = (v1 + v2) / (2.0 * h_dist)
    return ear, coords


def play_alarm():
    try:
        frequency = 1000
        duration = 400
        sample_rate = 44100

        t = np.linspace(0, duration/1000, int(sample_rate * duration/1000), False)
        beep = np.sin(frequency * 2 * np.pi * t)
        beep = (beep * 32767).astype(np.int16)

        stereo = np.column_stack([beep, beep])
        sound = pygame.sndarray.make_sound(stereo)
        sound.play()
    except:
        pass


def send_email_async(subject, body, attachment):
    threading.Thread(
        target=send_email_alert,
        args=(subject, body, attachment),
        daemon=True
    ).start()


def send_email_alert(subject, body, attachment_path=None):
    try:
        msg = EmailMessage()
        msg['From'] = EMAIL_USER
        msg['To'] = ', '.join(ALERT_RECIPIENTS)
        msg['Subject'] = subject
        msg.set_content(body)

        if attachment_path and os.path.exists(attachment_path):
            with open(attachment_path, 'rb') as f:
                file_data = f.read()
                file_name = os.path.basename(attachment_path)
            msg.add_attachment(file_data, maintype='image',
                               subtype='jpeg', filename=file_name)

        with smtplib.SMTP_SSL(SMTP_SERVER, SMTP_PORT) as server:
            server.login(EMAIL_USER, EMAIL_APP_PASSWORD)
            server.send_message(msg)

        print("[INFO] Email Sent")

    except Exception as e:
        print("Email Error:", e)


# ================= MAIN =================

def main():

    base_options = python.BaseOptions(model_asset_path=MODEL_PATH)
    options = vision.FaceLandmarkerOptions(
        base_options=base_options,
        num_faces=1,
        running_mode=vision.RunningMode.VIDEO
    )

    detector = vision.FaceLandmarker.create_from_options(options)

    cap = cv2.VideoCapture(0)

    counter = 0
    drowsy_active = False

    print("[INFO] Started")

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        mp_image = mp.Image(
            image_format=mp.ImageFormat.SRGB,
            data=rgb
        )

        timestamp = int(time.time() * 1000)
        result = detector.detect_for_video(mp_image, timestamp)

        if result.face_landmarks:

            landmarks = result.face_landmarks[0]
            h, w = frame.shape[:2]

            ear_r, coords_r = eye_aspect_ratio(landmarks, R_EYE, w, h)
            ear_l, coords_l = eye_aspect_ratio(landmarks, L_EYE, w, h)
            ear = (ear_r + ear_l) / 2

            # Draw landmarks
            for (x, y) in coords_r + coords_l:
                cv2.circle(frame, (int(x), int(y)), 1, (0,255,0), -1)

            cv2.putText(frame, f"EAR: {ear:.3f}", (30,30),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0,255,255), 2)

            if ear < EAR_THRESHOLD:
                counter += 1

                if counter >= CONSECUTIVE_FRAMES and not drowsy_active:

                    drowsy_active = True

                    threading.Thread(target=play_alarm, daemon=True).start()

                    timestamp_str = time.strftime("%Y%m%d_%H%M%S")
                    snapshot_path = os.path.join(
                        SNAPSHOT_FOLDER,
                        f"drowsy_{timestamp_str}.jpg"
                    )

                    cv2.imwrite(snapshot_path, frame)

                    subject = "Driver Drowsiness Alert Your driver is drowsy check the present condition and contact "
                    body = f"Drowsiness detected at {time.strftime('%Y-%m-%d %H:%M:%S')}"

                    send_email_async(subject, body, snapshot_path)

            else:
                counter = 0
                drowsy_active = False

        cv2.imshow("Drowsiness Detection", frame)

        if cv2.waitKey(1) & 0xFF == 27:
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
import cv2
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision
import numpy as np
import time
import threading
import pygame
import os
from math import hypot
import smtplib
from email.message import EmailMessage

# ================= CONFIG =================
EAR_THRESHOLD = 0.23
CONSECUTIVE_FRAMES = 20

SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 465
EMAIL_USER = "chandanchandu88764@gmail.com"
EMAIL_APP_PASSWORD = "ocfa tyvl zekd fstu"
ALERT_RECIPIENTS = ["schandan280705@gmail.com"]

SNAPSHOT_FOLDER = "snapshots"
os.makedirs(SNAPSHOT_FOLDER, exist_ok=True)

MODEL_PATH = 'face_landmarker.task'

R_EYE = [33, 160, 158, 133, 153, 144]
L_EYE = [362, 385, 387, 263, 373, 380]

pygame.init()
pygame.mixer.init()

# ================= FUNCTIONS =================

def eye_aspect_ratio(landmarks, eye_indices, w, h):
    coords = []
    for idx in eye_indices:
        lm = landmarks[idx]
        coords.append((lm.x * w, lm.y * h))  # keep float

    p1, p2, p3, p4, p5, p6 = coords

    v1 = hypot(p2[0]-p6[0], p2[1]-p6[1])
    v2 = hypot(p3[0]-p5[0], p3[1]-p5[1])
    h_dist = hypot(p1[0]-p4[0], p1[1]-p4[1])

    if h_dist == 0:
        return 0, coords

    ear = (v1 + v2) / (2.0 * h_dist)
    return ear, coords


def play_alarm():
    try:
        frequency = 1000
        duration = 400
        sample_rate = 44100

        t = np.linspace(0, duration/1000, int(sample_rate * duration/1000), False)
        beep = np.sin(frequency * 2 * np.pi * t)
        beep = (beep * 32767).astype(np.int16)

        stereo = np.column_stack([beep, beep])
        sound = pygame.sndarray.make_sound(stereo)
        sound.play()
    except:
        pass


def send_email_async(subject, body, attachment):
    threading.Thread(
        target=send_email_alert,
        args=(subject, body, attachment),
        daemon=True
    ).start()


def send_email_alert(subject, body, attachment_path=None):
    try:
        msg = EmailMessage()
        msg['From'] = EMAIL_USER
        msg['To'] = ', '.join(ALERT_RECIPIENTS)
        msg['Subject'] = subject
        msg.set_content(body)

        if attachment_path and os.path.exists(attachment_path):
            with open(attachment_path, 'rb') as f:
                file_data = f.read()
                file_name = os.path.basename(attachment_path)
            msg.add_attachment(file_data, maintype='image',
                               subtype='jpeg', filename=file_name)

        with smtplib.SMTP_SSL(SMTP_SERVER, SMTP_PORT) as server:
            server.login(EMAIL_USER, EMAIL_APP_PASSWORD)
            server.send_message(msg)

        print("[INFO] Email Sent")

    except Exception as e:
        print("Email Error:", e)


# ================= MAIN =================

def main():

    base_options = python.BaseOptions(model_asset_path=MODEL_PATH)
    options = vision.FaceLandmarkerOptions(
        base_options=base_options,
        num_faces=1,
        running_mode=vision.RunningMode.VIDEO
    )

    detector = vision.FaceLandmarker.create_from_options(options)

    cap = cv2.VideoCapture(0)

    counter = 0
    drowsy_active = False

    print("[INFO] Started")

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        mp_image = mp.Image(
            image_format=mp.ImageFormat.SRGB,
            data=rgb
        )

        timestamp = int(time.time() * 1000)
        result = detector.detect_for_video(mp_image, timestamp)

        if result.face_landmarks:

            landmarks = result.face_landmarks[0]
            h, w = frame.shape[:2]

            ear_r, coords_r = eye_aspect_ratio(landmarks, R_EYE, w, h)
            ear_l, coords_l = eye_aspect_ratio(landmarks, L_EYE, w, h)
            ear = (ear_r + ear_l) / 2

            # Draw landmarks
            for (x, y) in coords_r + coords_l:
                cv2.circle(frame, (int(x), int(y)), 1, (0,255,0), -1)

            cv2.putText(frame, f"EAR: {ear:.3f}", (30,30),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0,255,255), 2)

            if ear < EAR_THRESHOLD:
                counter += 1

                if counter >= CONSECUTIVE_FRAMES and not drowsy_active:

                    drowsy_active = True

                    threading.Thread(target=play_alarm, daemon=True).start()

                    timestamp_str = time.strftime("%Y%m%d_%H%M%S")
                    snapshot_path = os.path.join(
                        SNAPSHOT_FOLDER,
                        f"drowsy_{timestamp_str}.jpg"
                    )

                    cv2.imwrite(snapshot_path, frame)

                    subject = "Driver Drowsiness Alert Your driver is drowsy check the present condition and contact "
                    body = f"Drowsiness detected at {time.strftime('%Y-%m-%d %H:%M:%S')}"

                    send_email_async(subject, body, snapshot_path)

            else:
                counter = 0
                drowsy_active = False

        cv2.imshow("Drowsiness Detection", frame)

        if cv2.waitKey(1) & 0xFF == 27:
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
