import tkinter as tk
from tkinter import ttk
import yt_dlp
import pygame
import threading
import os

class MusicPlayer:
    def __init__(self, root):
        self.root = root
        self.root.title("Ad-Free Music Player")
        self.root.geometry("450x550")
        self.root.configure(bg="#111827")

        pygame.mixer.init()

        # UI Elements
        tk.Label(root, text="Music Hub", bg="#111827", fg="#f43f5e", font=("Inter", 24, "bold")).pack(pady=30)
        
        self.cover = tk.Frame(root, width=200, height=200, bg="#1f2937")
        self.cover.pack(pady=10)
        tk.Label(self.cover, text="♫", bg="#1f2937", fg="#374151", font=("Inter", 80)).place(relx=0.5, rely=0.5, anchor="center")

        self.track_name = tk.Label(root, text="No track playing", bg="#111827", fg="#94a3b8", font=("Inter", 10))
        self.track_name.pack(pady=20)

        # Controls
        ctrl_frame = tk.Frame(root, bg="#111827")
        ctrl_frame.pack(pady=10)

        self.prev_btn = tk.Button(ctrl_frame, text="⏮", bg="#111827", fg="white", border=0, font=("Inter", 20))
        self.prev_btn.grid(row=0, column=0, padx=20)

        self.play_btn = tk.Button(ctrl_frame, text="▶", bg="#f43f5e", fg="white", border=0, font=("Inter", 24), width=2, height=1, command=self.search_and_play)
        self.play_btn.grid(row=0, column=1, padx=20)

        self.next_btn = tk.Button(ctrl_frame, text="⏭", bg="#111827", fg="white", border=0, font=("Inter", 20))
        self.next_btn.grid(row=0, column=2, padx=20)

        # Search
        self.search_entry = tk.Entry(root, width=35, bg="#1f2937", fg="white", border=0, font=("Inter", 10))
        self.search_entry.pack(pady=20, ipady=8)
        self.search_entry.insert(0, "Enter song name...")

        # Watermark
        tk.Label(root, text="Nikhil from Anurag University", bg="#111827", fg="#334155", font=("Inter", 8)).pack(side="bottom", pady=20)

    def search_and_play(self):
        query = self.search_entry.get()
        if not query or query == "Enter song name...": return

        def task():
            self.track_name.config(text="Searching...")
            ydl_opts = {
                'format': 'bestaudio/best',
                'noplaylist': True,
                'quiet': True,
            }
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(f"ytsearch:{query}", download=False)['entries'][0]
                url = info['url']
                title = info['title']
                
            self.track_name.config(text=f"Playing: {title[:30]}...")
            pygame.mixer.music.load(url) # This might require a stream-compatible build or local download
            pygame.mixer.music.play()

        threading.Thread(target=task, daemon=True).start()

if __name__ == "__main__":
    root = tk.Tk()
    app = MusicPlayer(root)
    root.mainloop()
