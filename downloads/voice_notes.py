import tkinter as tk
from tkinter import scrolledtext, messagebox
import speech_recognition as sr
import threading

class VoiceNotes:
    def __init__(self, root):
        self.root = root
        self.root.title("Voice-to-Notes Tool")
        self.root.geometry("600x500")
        self.root.configure(bg="#0f172a")

        self.recognizer = sr.Recognizer()
        self.listening = False

        # Header
        tk.Label(root, text="Voice Notes", bg="#0f172a", fg="#10b981", font=("Inter", 24, "bold")).pack(pady=20)

        # Text Area
        self.text_area = scrolledtext.ScrolledText(root, width=60, height=15, font=("Inter", 11), bg="#1e293b", fg="white", border=0, padx=10, pady=10)
        self.text_area.pack(pady=10, padx=30)

        # Controls
        self.record_btn = tk.Button(root, text="START LISTENING", command=self.toggle_listening, bg="#10b981", fg="white", font=("Inter", 12, "bold"), border=0, cursor="hand2", pady=12)
        self.record_btn.pack(pady=10, width=400)

        self.save_btn = tk.Button(root, text="SAVE TO FILE", command=self.save_file, bg="#334155", fg="white", font=("Inter", 10), border=0, cursor="hand2")
        self.save_btn.pack(pady=5)

        self.status_label = tk.Label(root, text="Click 'Start' and speak clearly", bg="#0f172a", fg="#94a3b8", font=("Inter", 9))
        self.status_label.pack(pady=10)

        # Watermark
        tk.Label(root, text="Nikhil from Anurag University", bg="#0f172a", fg="#334155", font=("Inter", 8)).pack(side="bottom", pady=20)

    def toggle_listening(self):
        if not self.listening:
            self.listening = True
            self.record_btn.config(text="LISTENING (Click to Stop)", bg="#ef4444")
            threading.Thread(target=self.listen_loop, daemon=True).start()
        else:
            self.listening = False
            self.record_btn.config(text="START LISTENING", bg="#10b981")

    def listen_loop(self):
        while self.listening:
            with sr.Microphone() as source:
                self.status_label.config(text="Listening...", fg="#10b981")
                try:
                    audio = self.recognizer.listen(source, timeout=5, phrase_time_limit=10)
                    text = self.recognizer.recognize_google(audio)
                    self.text_area.insert(tk.END, text + " ")
                    self.text_area.see(tk.END)
                except sr.WaitTimeoutError:
                    continue
                except Exception as e:
                    print(f"Error: {e}")
                    continue
        self.status_label.config(text="Stopped listening.", fg="#94a3b8")

    def save_file(self):
        content = self.text_area.get("1.0", tk.END)
        if content.strip():
            with open("my_notes.txt", "w") as f:
                f.write(content)
            messagebox.showinfo("Success", "Notes saved to my_notes.txt")
        else:
            messagebox.showwarning("Warning", "Note is empty!")

if __name__ == "__main__":
    root = tk.Tk()
    app = VoiceNotes(root)
    root.mainloop()
