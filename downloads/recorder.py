import tkinter as tk
from tkinter import ttk, messagebox
from pynput import mouse, keyboard
import time
import json
import threading

class InputRecorder:
    def __init__(self, root):
        self.root = root
        self.root.title("Input Recorder & Player")
        self.root.geometry("500x400")
        self.root.configure(bg="#0f172a")

        self.recording = False
        self.actions = []
        self.start_time = 0

        # Header
        tk.Label(root, text="Macro Recorder", bg="#0f172a", fg="#a855f7", font=("Inter", 20, "bold")).pack(pady=20)

        # Control Panel
        self.status_label = tk.Label(root, text="Status: Ready", bg="#0f172a", fg="#94a3b8", font=("Inter", 12))
        self.status_label.pack(pady=10)

        self.record_btn = tk.Button(root, text="START RECORDING", command=self.toggle_record, bg="#ef4444", fg="white", font=("Inter", 10, "bold"), border=0, width=20, pady=10)
        self.record_btn.pack(pady=10)

        self.play_btn = tk.Button(root, text="REPLAY ACTIONS", command=self.play_actions, bg="#22c55e", fg="white", font=("Inter", 10, "bold"), border=0, width=20, pady=10)
        self.play_btn.pack(pady=10)

        tk.Label(root, text="Press ESC to stop recording", bg="#0f172a", fg="#475569", font=("Inter", 9)).pack(pady=10)

        # Watermark
        tk.Label(root, text="Nikhil from Anurag University", bg="#0f172a", fg="#334155", font=("Inter", 8)).pack(side="bottom", pady=20)

    def on_press(self, key):
        if key == keyboard.Key.esc:
            self.stop_recording()
            return False
        self.actions.append({
            'type': 'key_press',
            'key': str(key),
            'time': time.time() - self.start_time
        })

    def on_click(self, x, y, button, pressed):
        if self.recording:
            self.actions.append({
                'type': 'mouse_click',
                'x': x, 'y': y,
                'button': str(button),
                'pressed': pressed,
                'time': time.time() - self.start_time
            })

    def toggle_record(self):
        if not self.recording:
            self.actions = []
            self.recording = True
            self.start_time = time.time()
            self.status_label.config(text="Status: Recording...", fg="#ef4444")
            self.record_btn.config(text="STOP (ESC)", bg="#334155")
            
            # Start listeners
            self.key_listener = keyboard.Listener(on_press=self.on_press)
            self.mouse_listener = mouse.Listener(on_click=self.on_click)
            self.key_listener.start()
            self.mouse_listener.start()
        else:
            self.stop_recording()

    def stop_recording(self):
        self.recording = False
        self.status_label.config(text=f"Status: Recorded {len(self.actions)} actions", fg="#94a3b8")
        self.record_btn.config(text="START RECORDING", bg="#ef4444")
        try:
            self.key_listener.stop()
            self.mouse_listener.stop()
        except: pass

    def play_actions(self):
        if not self.actions:
            messagebox.showwarning("Warning", "No actions recorded yet!")
            return
        
        def run_replay():
            m_controller = mouse.Controller()
            k_controller = keyboard.Controller()
            self.status_label.config(text="Status: Replaying...", fg="#22c55e")
            
            last_time = 0
            for action in self.actions:
                time.sleep(action['time'] - last_time)
                last_time = action['time']
                
                if action['type'] == 'key_press':
                    # Simplified key replay
                    try: k_controller.press(eval(action['key']))
                    except: pass
                elif action['type'] == 'mouse_click':
                    m_controller.position = (action['x'], action['y'])
                    if action['pressed']: m_controller.press(eval(action['button']))
                    else: m_controller.release(eval(action['button']))
            
            self.status_label.config(text="Status: Playback Finished", fg="#94a3b8")

        threading.Thread(target=run_replay, daemon=True).start()

if __name__ == "__main__":
    root = tk.Tk()
    app = InputRecorder(root)
    root.mainloop()
