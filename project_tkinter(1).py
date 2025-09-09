import tkinter as tk
from pytube import YouTube
from tkinter import ttk
from tkinter import messagebox
import os
import re

window = tk.Tk()
window.geometry("500x600")
window.title('Youtube Video Downloader')
window.resizable(False,False)
window.configure(bg="#f0f1f5")

video_link = tk.StringVar()

tabControl = ttk.Notebook(window)  
    
tab1 = ttk.Frame(tabControl) 
tab2 = ttk.Frame(tabControl,height=320) 
  
tabControl.add(tab1, text ='Downloaded videos') 
tabControl.add(tab2, text ='Downloading videos') 
tabControl.place(x=10,y=150)   
tabControl.pack(padx=10,pady=10,expand = True,fill='x',anchor='s') 

video_button = tk.Button(tab1,text='Play Now',font='hecterica 18',command=open)

downloaded_videos = tk.Listbox(tab1,height=500)
downloaded_videos.place(x=10,y=155)
#downloading_videos = tk.Label(tab2,font='arial 16')

def download_video():
    #url = YouTube(video_link.get())
    #video_name = url.title
    #video_name.extend(downloading_videos)
    #video = url.streams.first()
    #downloaded_videos = []
    #video.download()#.append(downloaded_videos)
    #print(os.listdir())
    video_list = []
    for video in os.listdir:
        downloaded_videos.insert(f'{video}')
        #want to get into the list of files in the directory and return the ones that end with .mp4
    #video_name.extend(downloaded_videos)
    #messagebox(window, text = 'Your Video has been successfully downloaded!', font = 'arial 15',fg="White",bg="#EC7063").place(x= 10 , y = 140)
    


url_entry = tk.Entry(window,textvariable= video_link,width=25,bg='#fff',font='Arial 24')
url_entry.place(x=30,y=60)

url_label= tk.Label(window,text='Paste url here',font='arial 16',justify='left')
url_label.place(x=30,y=20)

#download_btn = tk.Button(window,text='DOWNLOAD NOW',font='arial 18',command=download_video())#
download_btn = tk.Button(window,text='DOWNLOAD NOW',font='bold 20',command=download_video,height=2,width=20)
download_btn.pack(padx=50,pady=50)
download_btn.place(x=100,y=130)

#feedback_label = tk.Label(window,text='feedback text',font='arial 16',fg='blue')

"""
information_side = tk.Label(window)
information_side.place(x=10,y=150)

list_bar=tk.Menu(information_side)

downloaded_menu = tk.Button(window,text='Downloaded videos',font='arial 15')
downloaded_menu.place(x=10,y=150)

downloading_tab = tk.Button(window,text='Downloading videos',font='arial 15')
downloading_tab.place(x=200,y=150)
#downloaded_menu.add_command(label='Downloaded Videos')
"""



  
#ttk.Label(tab1, text ="Downloaded videos").grid(column = 4,row = 0,padx = 30,pady = 30)   
#ttk.Label(tab2, text ="Downloading Videos").grid(column = 4,row = 0,padx = 30,pady = 30) 
  


window.mainloop()

"""
import tkinter as tk
from pytube import YouTube
 
 
def Download_Video():     
    url =YouTube(str(link.get()))
    video = url.streams.first()
    video.download()
    tk.Label(window, text = 'Your Video is downloaded!', font = 'arial 15',fg="White",bg="#EC7063").place(x= 10 , y = 140)  
 
window = tk.Tk()
window.geometry("600x200")
window.config(bg="#EC7063")
window.resizable(width=False,height=False)
window.title('YouTube Video Downloader')
 
link = tk.StringVar()
tk.Label(window,text = '                   Youtube Video Downloader                    ', font ='arial 20 bold',fg="White",bg="Black").pack()
tk.Label(window, text = 'Paste Your YouTube Link Here:', font = 'arial 20 bold',fg="Black",bg="#EC7063").place(x= 5 , y = 60)
link_enter = tk.Entry(window, width = 53,textvariable = link,font = 'arial 15 bold',bg="lightgreen").place(x = 5, y = 100)
tk.Button(window,text = 'DOWNLOAD VIDEO', font = 'arial 15 bold' ,fg="white",bg = 'black', padx = 2,command=Download_Video).place(x=385 ,y = 140)
 
window.mainloop()
"""