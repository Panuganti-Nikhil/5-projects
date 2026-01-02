import cv2
import dlib
from scipy.spatial import distance
import pygame
import tkinter as tk
from tkinter import ttk
import threading

def calculate_EAR(eye):
    A = distance.euclidean(eye[1], eye[5])
    B = distance.euclidean(eye[2], eye[4])
    C = distance.euclidean(eye[0], eye[3])
    ear_aspect_ratio = (A + B) / (2.0 * C)
    return ear_aspect_ratio

class EyeAlarm:
    def __init__(self, root):
        self.root = root
        self.root.title("Eye Detection Alarm")
        self.root.geometry("400x300")
        self.root.configure(bg="#020617")

        pygame.mixer.init()
        # Note: User would need an alarm.wav in the same directory
        self.alarm_sound = None 

        self.running = False
        
        tk.Label(root, text="Eye Monitor", bg="#020617", fg="#38bdf8", font=("Inter", 20, "bold")).pack(pady=20)
        
        self.status_label = tk.Label(root, text="Status: IDLE", bg="#020617", fg="#94a3b8", font=("Inter", 12))
        self.status_label.pack(pady=10)

        self.start_btn = tk.Button(root, text="START MONITORING", command=self.toggle, bg="#0ea5e9", fg="white", font=("Inter", 10, "bold"), border=0, width=20, pady=10)
        self.start_btn.pack(pady=10)

        # Watermark
        tk.Label(root, text="Nikhil from Anurag University", bg="#020617", fg="#1e293b", font=("Inter", 8)).pack(side="bottom", pady=20)

    def toggle(self):
        if not self.running:
            self.running = True
            self.start_btn.config(text="STOP MONITORING", bg="#ef4444")
            threading.Thread(target=self.run_logic, daemon=True).start()
        else:
            self.running = False
            self.start_btn.config(text="START MONITORING", bg="#0ea5e9")

    def run_logic(self):
        cap = cv2.VideoCapture(0)
        hog_face_detector = dlib.get_frontal_face_detector()
        # Requires shape_predictor_68_face_landmarks.dat
        try:
            dlib_facelandmark = dlib.shape_predictor("shape_predictor_68_face_landmarks.dat")
        except:
            self.status_label.config(text="Error: dlib model missing")
            return

        while self.running:
            _, frame = cap.read()
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            faces = hog_face_detector(gray)

            for face in faces:
                face_landmarks = dlib_facelandmark(gray, face)
                leftEye = []
                rightEye = []

                for n in range(36, 42):
                    x = face_landmarks.part(n).x
                    y = face_landmarks.part(n).y
                    leftEye.append((x, y))

                for n in range(42, 48):
                    x = face_landmarks.part(n).x
                    y = face_landmarks.part(n).y
                    rightEye.append((x, y))

                left_ear = calculate_EAR(leftEye)
                right_ear = calculate_EAR(rightEye)
                ear = (left_ear + right_ear) / 2

                if ear < 0.20:
                    self.status_label.config(text="DROWSINESS DETECTED!", fg="#ef4444")
                    # Play alarm sound logic here
                else:
                    self.status_label.config(text="Status: Active & Alert", fg="#22c55e")

        cap.release()
        cv2.destroyAllWindows()

if __name__ == "__main__":
    root = tk.Tk()
    app = EyeAlarm(root)
    root.mainloop()
