import tkinter as tk
import yt_dlp
from pytube import YouTube, Playlist
from tkinter import PhotoImage,ttk, messagebox, filedialog
import os
import platform
import subprocess
import threading
import math
import queue

TESTING_MODE = True
class CircularSpinner(tk.Canvas):
    def __init__(self, parent, size=100, line_width=5, line_count=12, **kwargs):
        super().__init__(parent, width=size, height=size, bg=kwargs.get('bg', 'white'), highlightthickness=0)
        self.size = size
        self.line_width = line_width
        self.line_count = line_count
        self.angle_step = 360 / self.line_count
        self.angle = 0
        self.lines = []
        self._create_spinner_lines()
        self.after(100, self._update_spinner)

    def _create_spinner_lines(self):
        center = self.size / 2
        for i in range(self.line_count):
            angle_rad = math.radians(i * self.angle_step)
            x = center + (center - self.line_width) * math.cos(angle_rad)
            y = center + (center - self.line_width) * math.sin(angle_rad)
            line = self.create_line(center, center, x, y, width=self.line_width, fill="gray", capstyle=tk.ROUND)
            self.lines.append(line)

    def _update_spinner(self):
        for i, line in enumerate(self.lines):
            color = "gray" if (i * self.angle_step) % 360 > self.angle else "light blue"
            self.itemconfig(line, fill=color)
        self.angle = (self.angle + self.angle_step) % 360
        self.after(100, self._update_spinner)



class VideoDownloaderApp:
    def __init__(self, root):
        self.root = root
        img = PhotoImage(file=r'C:\Users\cellusys coding pc\Desktop\Gg_temp\youtube_video_play_logo_music_icon.png')
        self.root.iconphoto(True, img)
        self.root.geometry("700x600")
        self.root.title('YouTube Video Downloader')
        self.root.resizable(False, False)
        self.root.configure(bg="#f0f1f5")
        self.load_settings()

        self.video_link = tk.StringVar(value= 'https://www.youtube.com/watch?v=KgSIbnegeSQ' if TESTING_MODE else None)
        #answer = filedialog.askdirectory(parent=root,initialdir=os.getcwd(),title="Please select a folder:")
        #self.video_directory = answer#"C:/Users/cellusys coding pc/Desktop/Efua_temp"
        
        self.create_widgets()
        self.spinner = CircularSpinner(self.root, size=50, line_width=1, line_count=50, bg='white')

        self.progress_queue = queue.Queue()
        self.check_progress_queue()

    def start_spinner(self):
        print("spinner called")
        self.spinner.pack(anchor='center')

    def stop_spinner(self):
        print("spinner stopped")
        self.spinner.pack_forget()

    def create_widgets(self):
        frame = tk.Frame(self.root, bg="#f0f1f5")
        frame.pack(pady=10)

        self.spinner = CircularSpinner(frame, size=50, line_width=1, line_count=50, bg='white')

        url_label = tk.Label(frame, text='Paste URL here', font=('Helvetica',16,'italic'), bg="#f0f1f5",fg="#333")
        url_label.grid(row=0, column=0, padx=10, pady=10, sticky='w')

        self.url_entry = tk.Entry(frame, textvariable=self.video_link, width=50, bg='#fff',fg='#333', font='Arial 16',bd=2,relief=tk.SUNKEN)
        self.url_entry.grid(row=1, column=0, padx=6, pady=10, sticky='w')

        paste_btn = tk.Button(frame,text='paste',font='bold 16',command=self.paste_url,height=1,bg='#4CAF50',fg='white',relief=tk.FLAT)
        paste_btn.grid(row=1,column=1,sticky='e')

        frame.grid_columnconfigure(0, weight=1)  # Left padding
        frame.grid_columnconfigure(1, weight=0)  # URL entry and button columns
        frame.grid_columnconfigure(2, weight=1)  # Right padding


        download_btn = tk.Button(frame, text='DOWNLOAD NOW', font='bold 16', command=self.download_video, height=2, width=20,bg='#FF5722',fg='white',relief=tk.RAISED)
        download_btn.grid(row=2, column=0, columnspan=3 ,padx=10, pady=10, sticky='n')

        settings_icon = PhotoImage(file=r'C:\Users\cellusys coding pc\Desktop\Project_Gg\settings_tools_icon.png')  # Change to the correct path
        settings_icon = settings_icon.subsample(2,2)
        settings_button = tk.Button(frame, image=settings_icon, command=self.open_settings_window)
        settings_button.image = settings_icon
        settings_button.grid(row=0,column=1, padx=10, pady=10)
        

        
        self.tabControl = ttk.Notebook(self.root)
        
        self.tab1 = ttk.Frame(self.tabControl)
        self.tab2 = ttk.Frame(self.tabControl)
        
        self.tabControl.add(self.tab1, text='Downloaded videos')
        self.tabControl.add(self.tab2, text='Downloading videos')
        self.tabControl.pack(expand=True, fill='both', padx=10, pady=10)

        self.downloaded_frame = self.create_scrollable_frame(self.tab1)
        self.downloading_frame = self.create_scrollable_frame(self.tab2)

        self.download_progress = {}

        self.refresh_video_list()

    def create_scrollable_frame(self, parent):
        canvas = tk.Canvas(parent)
        scrollbar = ttk.Scrollbar(parent, orient="vertical", command=canvas.yview)
        scrollable_frame = ttk.Frame(canvas)

        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(
                scrollregion=canvas.bbox("all")
            )
        )

        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        return scrollable_frame

    def download_video(self):
        print("download tapped")
        
        video_url = self.video_link.get()
        if not video_url:
            messagebox.showwarning("Input Error", "Please paste a YouTube URL.")
            return

        self.start_spinner()
        threading.Thread(target=self.download_thread, args=(video_url,)).start()
        

    def download_thread(self, video_url):
        try:
            if 'playlist' in video_url:
                with yt_dlp.YoutubeDL({'extract_flat': True}) as ydl:
                    playlist_info = ydl.extract_info(video_url, download=False)
                for entry in playlist_info['entries']:
                    self.download_single_video(entry['url'])
            else:
                self.download_single_video(video_url)
            messagebox.showinfo("Success", "Your videos have been successfully downloaded!")
            self.refresh_video_list()
        except Exception as e:
            print(e)
            messagebox.showerror("Error", f"An error occurred: {e}")
        finally:
            self.stop_spinner()


    def download_single_video(self, video_url):
    # Define options directly within the method
        ydl_opts = {
        'format': 'best',  # Choose the best quality format
        'outtmpl': os.path.join(self.video_directory, '%(title)s.%(ext)s'),
        'progress_hooks': [self.ydl_hook],  # Use the hook function to update UI
    }

    # Use the YoutubeDL class from yt-dlp to download the video
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info_dict = ydl.extract_info(video_url, download=True)
            video_title = info_dict.get('title', None)
            self.show_progress(video_title, 100)

    def ydl_hook(self, d):
        if d['status'] == 'downloading':
            filename = os.path.basename(d['filename'])
            total_bytes = d.get('total_bytes', 1)
            downloaded_bytes = d.get('downloaded_bytes', 0)
            progress_percentage = (downloaded_bytes / total_bytes) * 100
            self.progress_queue.put((filename, progress_percentage))
        elif d['status'] == 'finished':
            filename = os.path.basename(d['filename'])
            self.progress_queue.put((filename, 100))

    def check_progress_queue(self):
        try:
            while True:
                title, percentage = self.progress_queue.get_nowait()
                self.show_progress(title, percentage)
        except queue.Empty:
            pass
        self.root.after(100, self.check_progress_queue)  # Check the queue every 100ms



    def on_progress(self, stream, chunk, bytes_remaining):
        total_size = stream.filesize
        bytes_downloaded = total_size - bytes_remaining
        percentage_of_completion = bytes_downloaded / total_size * 100
        self.update_progress(stream.title, percentage_of_completion)

    def show_progress(self, title, percentage):
        if title not in self.download_progress:
            frame = tk.Frame(self.downloading_frame, bg="white")
            frame.pack(fill=tk.X, pady=2, padx=5)
            label = tk.Label(frame, text=title, bg="white")
            label.pack(side=tk.LEFT, padx=5, pady=5)
            progress_bar = ttk.Progressbar(frame, orient='horizontal', mode='determinate', maximum=100, value=percentage)
            progress_bar.pack(side=tk.RIGHT, fill=tk.X, padx=5, pady=5, expand=True)
            self.download_progress[title] = progress_bar
        #else:
        self.update_progress(title, percentage)

    def update_progress(self, title, percentage):
        if title in self.download_progress:
            self.download_progress[title]['value'] = percentage
            self.download_progress[title].update_idletasks()

    def refresh_video_list(self):
        for widget in self.downloaded_frame.winfo_children():
            widget.destroy()
        
        for video in os.listdir(self.video_directory):
            if video.endswith(('.mp4', '.mkv', '.avi')):
                self.add_video_entry(video)

    def open_settings_window(self):
        settings_window = tk.Toplevel(self.root)
        settings_window.title("Settings")
        settings_window.geometry("400x200")
        settings_window.resizable(False, False)
        settings_window.configure(bg="#f0f1f5")

        # Directory Selection
        dir_label = tk.Label(settings_window, text="Download Directory:", bg="#f0f1f5")
        dir_label.pack(pady=10)
        
        dir_entry = tk.Entry(settings_window, width=40)
        dir_entry.insert(0, self.video_directory)  # Pre-fill with the current directory
        dir_entry.pack(pady=10)
        
        browse_button = tk.Button(settings_window, text="Browse", command=lambda: self.select_directory(dir_entry))
        browse_button.pack(pady=5)

        save_button = tk.Button(settings_window, text="Save", command=lambda: self.save_settings(dir_entry.get(), settings_window))
        save_button.pack(pady=10)

    def select_directory(self, dir_entry):
        selected_dir = filedialog.askdirectory(parent=self.root, initialdir=os.getcwd(), title="Select Download Directory")
        if selected_dir:
            dir_entry.delete(0, tk.END)
            dir_entry.insert(0, selected_dir)

    def save_settings(self, new_directory, settings_window):
        self.video_directory = new_directory
        settings_window.destroy()
        
        # Save the directory to a file for persistence (optional)
        with open('settings.txt', 'w') as f:
            f.write(self.video_directory)

    def load_settings(self):
        try:
            with open('settings.txt', 'r') as f:
                self.video_directory = f.read().strip()
        except FileNotFoundError:
            self.video_directory = os.getcwd()  # Default to current directory


    def add_video_entry(self, video):
        video_entry_frame = tk.Frame(self.downloaded_frame, bg="white")
        video_entry_frame.pack(fill=tk.X, pady=2, padx=5)
        
        video_label = tk.Label(video_entry_frame, text=video, bg="white")
        video_label.pack(side=tk.LEFT, padx=5, pady=5)
        
        play_img = PhotoImage(file = r'C:\Users\cellusys coding pc\Desktop\Gg_temp\play_circle_icon.png')
        play_img = play_img.subsample(2, 2)

        play_button = tk.Button(video_entry_frame, image=play_img, command=lambda v=video: self.play_video(v))
        play_button.image = play_img
        play_button.pack(side=tk.RIGHT, padx=5, pady=5)

    def play_video(self, video):
        video_path = os.path.join(self.video_directory, video)
        
        try:
            if platform.system() == "Windows":
                os.startfile(video_path)
            elif platform.system() == "Darwin":
                subprocess.call(("open", video_path))
            else:  # Assume Linux or Unix
                subprocess.call(("xdg-open", video_path))
        except Exception as e:
            messagebox.showerror("Error", f"Could not open video: {e}")

    def paste_url(self):
        cliptext = self.root.clipboard_get()
        self.url_entry.insert(tk.END,cliptext)

if __name__ == "__main__":
    root = tk.Tk()
    app = VideoDownloaderApp(root)
    root.mainloop()
