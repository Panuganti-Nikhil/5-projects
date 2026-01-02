import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import yt_dlp
import os
import threading

class YTDownloader:
    def __init__(self, root):
        self.root = root
        self.root.title("YT Music & Video Downloader")
        self.root.geometry("600x450")
        self.root.configure(bg="#1e293b")

        self.style = ttk.Style()
        self.style.theme_use('clam')
        self.style.configure("TLabel", background="#1e293b", foreground="#f1f5f9", font=("Inter", 10))
        self.style.configure("TButton", font=("Inter", 10, "bold"))

        # Header
        self.header = tk.Label(root, text="YT Downloader", bg="#1e293b", fg="#6366f1", font=("Inter", 24, "bold"))
        self.header.pack(pady=20)

        # URL Input
        self.url_label = ttk.Label(root, text="YouTube URL:")
        self.url_label.pack(anchor="w", padx=40)
        self.url_entry = tk.Entry(root, width=60, font=("Inter", 10), bg="#0f172a", fg="white", insertbackground="white", border=0)
        self.url_entry.pack(pady=10, padx=40, ipady=8)

        # Format Selection
        self.format_label = ttk.Label(root, text="Select Format:")
        self.format_label.pack(anchor="w", padx=40)
        self.format_var = tk.StringVar(value="Best Video + Audio")
        self.format_menu = ttk.Combobox(root, textvariable=self.format_var, values=["Best Video + Audio", "Audio Only (MP3)"], state="readonly", width=57)
        self.format_menu.pack(pady=10, padx=40, ipady=5)

        # Progress Bar
        self.progress = ttk.Progressbar(root, orient="horizontal", length=520, mode="determinate")
        self.progress.pack(pady=20)

        # Download Button
        self.download_btn = tk.Button(root, text="DOWNLOAD NOW", command=self.start_download, bg="#6366f1", fg="white", font=("Inter", 12, "bold"), border=0, cursor="hand2")
        self.download_btn.pack(pady=10, ipadx=20, ipady=10)

        # Watermark
        self.watermark = tk.Label(root, text="Nikhil from Anurag University", bg="#1e293b", fg="#475569", font=("Inter", 8))
        self.watermark.pack(side="bottom", pady=10)

    def progress_hook(self, d):
        if d['status'] == 'downloading':
            p = d.get('_percent_str', '0%').replace('%','')
            try:
                self.progress['value'] = float(p)
                self.root.update_idletasks()
            except:
                pass

    def download_thread(self):
        url = self.url_entry.get()
        if not url:
            messagebox.showerror("Error", "Please enter a URL")
            return

        save_path = filedialog.askdirectory()
        if not save_path:
            return

        fmt = self.format_var.get()
        ydl_opts = {
            'progress_hooks': [self.progress_hook],
            'outtmpl': f'{save_path}/%(title)s.%(ext)s',
        }

        if fmt == "Audio Only (MP3)":
            ydl_opts.update({
                'format': 'bestaudio/best',
                'postprocessors': [{
                    'key': 'FFmpegExtractAudio',
                    'preferredcodec': 'mp3',
                    'preferredquality': '192',
                }],
            })

        try:
            self.download_btn.config(state="disabled", text="DOWNLOADING...")
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                ydl.download([url])
            messagebox.showinfo("Success", "Download Completed!")
        except Exception as e:
            messagebox.showerror("Error", str(e))
        finally:
            self.download_btn.config(state="normal", text="DOWNLOAD NOW")
            self.progress['value'] = 0

    def start_download(self):
        threading.Thread(target=self.download_thread, daemon=True).start()

if __name__ == "__main__":
    root = tk.Tk()
    app = YTDownloader(root)
    root.mainloop()
