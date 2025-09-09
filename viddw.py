# import tkinter as tk
# from pytube import YouTube
# from tkinter import ttk, messagebox 
# import os
# import platform
# import subprocess
# import threading

# class VideoDownloaderApp:
#     def __init__(self, root):
#         self.root = root
#         self.root.geometry("500x600")
#         self.root.title('YouTube Video Downloader')
#         self.root.resizable(False, False)
#         self.root.configure(bg="#f0f1f5")

#         self.video_link = tk.StringVar()
#         self.video_directory = "C:/Users/cellusys coding pc/Desktop/Efua_temp"

#         self.create_widgets()

#     def create_widgets(self):
#         url_label = tk.Label(self.root, text='Paste URL here', font='arial 16', justify='left')
#         url_label.place(x=30, y=20)

#         url_entry = tk.Entry(self.root, textvariable=self.video_link, width=25, bg='#fff', font='Arial 24')
#         url_entry.place(x=30, y=60)

#         download_btn = tk.Button(self.root, text='DOWNLOAD NOW', font='bold 20', command=self.download_video, height=2, width=20)
#         download_btn.place(x=100, y=130)

#         self.tabControl = ttk.Notebook(self.root)
        
#         self.tab1 = ttk.Frame(self.tabControl)
#         self.tab2 = ttk.Frame(self.tabControl, height=320)
        
#         self.tabControl.add(self.tab1, text='Downloaded videos')
#         self.tabControl.add(self.tab2, text='Downloading videos')
#         self.tabControl.place(x=10, y=150)
#         self.tabControl.pack(padx=10, pady=10, expand=True, fill='x', anchor='s')

#         self.downloaded_videos = tk.Listbox(self.tab1, height=300,width=10)
#         self.downloaded_videos.place(x=10, y=10)

#         video_button = tk.Button(self.tab1, text='Play Now', font='hecterica 18', command=self.play_selected_video)
#         video_button.place(x=10, y=500)

#         self.progress_label = tk.Label(self.tab2,text='Downloading',font='arial 16')
#         self.show_progress = ttk.Progressbar(self.progress_label,orient='horizontal',mode='determinate',maximum=100,value=0)

        
#         self.refresh_video_list()

#     def download_video(self):
#         url = YouTube(self.video_link.get())
#         video = url.streams.first()
#         threading.Thread(target=url.register_on_progress_callback(self.show_progress)).start()
#         self.show_progress.start()
#         threading.Thread(target=video.download(self.video_directory)).start()
#         messagebox.showinfo("Success", "Your video has been successfully downloaded!")
#         self.refresh_video_list()

#     def refresh_video_list(self):
#         self.downloaded_videos.delete(0, tk.END)
#         for video in os.listdir(self.video_directory):
#             if video.endswith(('.mp4', '.mkv', '.avi')):
#                 self.downloaded_videos.insert(tk.END, video)

#     def play_selected_video(self):
#         selected_video = self.downloaded_videos.get(tk.ACTIVE)
#         if selected_video:
#             video_path = os.path.join(self.video_directory, selected_video)
#             try:
#                 if platform.system() == "Windows":
#                     os.startfile(video_path)
#                 elif platform.system() == "Darwin":
#                     subprocess.call(("open", video_path))
#                 else:  # Assume Linux or Unix
#                     subprocess.call(("xdg-open", video_path))
#             except Exception as e:
#                 messagebox.showerror("Error", f"Could not open video: {e}")

# if __name__ == "__main__":
#     root = tk.Tk()
#     app = VideoDownloaderApp(root)
#     root.mainloop()

import tkinter as tk
from pytube import YouTube, Playlist
from tkinter import PhotoImage,ttk, messagebox, filedialog
import os
import platform
import subprocess
import threading
import math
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

        self.video_link = tk.StringVar(value= 'https://www.youtube.com/watch?v=KgSIbnegeSQ' if TESTING_MODE else None)
        answer = filedialog.askdirectory(parent=root,initialdir=os.getcwd(),title="Please select a folder:")
        self.video_directory = answer#"C:/Users/cellusys coding pc/Desktop/Efua_temp"
        
        self.create_widgets()
        self.spinner = CircularSpinner(self.root, size=50, line_width=1, line_count=50, bg='white')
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

        url_label = tk.Label(frame, text='Paste URL here', font='arial 16', bg="#f0f1f5")
        url_label.grid(row=0, column=0, padx=10, pady=10, sticky='w')

        self.url_entry = tk.Entry(frame, textvariable=self.video_link, width=50, bg='#fff', font='Arial 16')
        self.url_entry.grid(row=1, column=0, padx=6, pady=10, sticky='w')

        paste_btn = tk.Button(frame,text='paste',font='bold 16',command=self.paste_url,height=1)
        paste_btn.grid(row=1,column=1,sticky='e')

        frame.grid_columnconfigure(0, weight=1)  # Left padding
        frame.grid_columnconfigure(1, weight=0)  # URL entry and button columns
        frame.grid_columnconfigure(2, weight=1)  # Right padding


        download_btn = tk.Button(frame, text='DOWNLOAD NOW', font='bold 16', command=self.download_video, height=2, width=20,)
        download_btn.grid(row=2, column=0, columnspan=3 ,padx=10, pady=10, sticky='n')

        #self.menu_bar = tk.Menu(frame)
        #self.root.config(menu=self.menu_bar)
        #settings_menu = tk.Menu(self.menu_bar)
        #settings_menu.add_command(label='Directory',command=open(tk.Toplevel(root)))
        #self.menu_bar.add_cascade(label='Settings',menu=settings_menu)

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
                playlist = Playlist(video_url)
                for url in playlist.video_urls:
                    self.download_single_video(url)
            else:
                self.download_single_video(video_url)
            messagebox.showinfo("Success", "Your videos have been successfully downloaded!")
            self.refresh_video_list()
        except Exception as e:
            print(e)
            messagebox.showerror("Error", f"An error occurred: {e}")
        finally:
            self.stop_spinner()

    def download_single_video(self, video_url): #***
        yt = YouTube(video_url, on_progress_callback=self.on_progress)
        title = yt.title
        length = yt.length
        views = yt.views
        author = yt.author
        description = yt.description
        print(title,length,views,author,description)
        video = yt.streams.get_highest_resolution()
        self.show_progress(video.title, 0)
        video.download(self.video_directory)
        self.update_progress(video.title, 100)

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
        else:
            self.update_progress(title, percentage)

    def update_progress(self, title, percentage):
        if title in self.download_progress:
            self.download_progress[title]['value'] = percentage

    def refresh_video_list(self):
        for widget in self.downloaded_frame.winfo_children():
            widget.destroy()
        
        for video in os.listdir(self.video_directory):
            if video.endswith(('.mp4', '.mkv', '.avi')):
                self.add_video_entry(video)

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
