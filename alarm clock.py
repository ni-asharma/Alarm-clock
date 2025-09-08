from tkinter import *
import datetime
import time
from threading import *
import pygame   # sound playback

# Create main window
root = Tk()
root.geometry("400x200")
root.title("Alarm Clock")

# Function for threading
def Threading():
    t1 = Thread(target=alarm)
    t1.start()

# Alarm function
def alarm():
    set_alarm_time = f"{hour.get()}:{minute.get()}:{second.get()}"
    while True:
        time.sleep(1)
        current_time = datetime.datetime.now().strftime("%H:%M:%S")
        print("Current:", current_time, " | Alarm:", set_alarm_time)

        if current_time == set_alarm_time:
            print("⏰ Time to Wake up!")
            pygame.mixer.init()
            pygame.mixer.music.load("alarm.mp3")   # your mp3 file
            pygame.mixer.music.play()
            break   # stop checking after playing

# Labels
Label(root, text="Alarm Clock", font=("Helvetica", 20, "bold"), fg="red").pack(pady=10)
Label(root, text="Set Time", font=("Helvetica", 15, "bold")).pack()

# Frame for time options
frame = Frame(root)
frame.pack()

# Hours dropdown
hour = StringVar(root)
hours = tuple(f"{i:02}" for i in range(24))  # 00-23
hour.set(hours[0])
OptionMenu(frame, hour, *hours).pack(side=LEFT)

# Minutes dropdown
minute = StringVar(root)
minutes = tuple(f"{i:02}" for i in range(60))  # 00-59
minute.set(minutes[0])
OptionMenu(frame, minute, *minutes).pack(side=LEFT)

# Seconds dropdown
second = StringVar(root)
seconds = tuple(f"{i:02}" for i in range(60))  # 00-59
second.set(seconds[0])
OptionMenu(frame, second, *seconds).pack(side=LEFT)

# Button to set alarm
Button(root, text="Set Alarm", font=("Helvetica", 15), command=Threading).pack(pady=20)

# Run Tkinter
root.mainloop()
