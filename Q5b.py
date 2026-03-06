import tkinter as tk
from tkinter import ttk
import threading
import requests
import time
import queue
import matplotlib.pyplot as plt

API_KEY = "5ada792c9ec42cd2a8934bbde1b1a094"

cities = ["Kathmandu","Pokhara","Biratnagar","Nepalgunj","Dhangadhi"]

data_queue = queue.Queue()

def get_weather(city):

    url=f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

    response=requests.get(url)
    data=response.json()

    temp=data["main"]["temp"]
    humidity=data["main"]["humidity"]
    pressure=data["main"]["pressure"]

    return city,temp,humidity,pressure


def fetch_sequential():

    start=time.time()

    results=[]

    for city in cities:
        results.append(get_weather(city))

    end=time.time()

    return results,end-start


def worker(city):

    result=get_weather(city)
    data_queue.put(result)


def fetch_parallel():

    start=time.time()

    threads=[]

    for city in cities:
        t=threading.Thread(target=worker,args=(city,))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

    results=[]

    while not data_queue.empty():
        results.append(data_queue.get())

    end=time.time()

    return results,end-start


def fetch_weather():

    table.delete(*table.get_children())

    seq_results,seq_time=fetch_sequential()

    par_results,par_time=fetch_parallel()

    for row in par_results:
        table.insert("",tk.END,values=row)

    seq_label.config(text=f"Sequential Time: {seq_time:.2f} sec")
    par_label.config(text=f"Parallel Time: {par_time:.2f} sec")

    plot_chart(seq_time,par_time)


def plot_chart(seq,par):

    methods=["Sequential","Parallel"]
    times=[seq,par]

    plt.bar(methods,times)
    plt.ylabel("Time (seconds)")
    plt.title("Sequential vs Parallel Weather Fetching")
    plt.show()


root=tk.Tk()
root.title("Weather Data Collector")

frame=ttk.Frame(root,padding=20)
frame.grid()

btn=ttk.Button(frame,text="Fetch Weather",command=fetch_weather)
btn.grid(row=0,column=0,pady=10)

columns=("City","Temperature","Humidity","Pressure")

table=ttk.Treeview(frame,columns=columns,show="headings")

for col in columns:
    table.heading(col,text=col)

table.grid(row=1,column=0)

seq_label=ttk.Label(frame,text="Sequential Time:")
seq_label.grid(row=2,column=0)

par_label=ttk.Label(frame,text="Parallel Time:")
par_label.grid(row=3,column=0)

root.mainloop()