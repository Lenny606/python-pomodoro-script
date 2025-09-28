from tkinter import *
import math

# CONSTANTS
PINK = "#FF69B4"
RED = "#FF0000"
GREEN = "#00FF00"
YELLOW = "#FFFF00"
FONT = "Courier"
WORK_MIN = 25
SHORT_BREAK_MIN = 5
LONG_BREAK_MIN = 20

# LOGIC
repetitions = 0
timer = None


def countdown(count):
    # format
    count_min = math.floor(count / 60)
    count_sec = count % 60
    if count < 0:
        start_timer()
    canvas.itemconfig(timer_text, text=f"{count_min}:{count_sec:02d}")
    global timer
    timer = window.after(1000, countdown, count - 1)


def start_timer():
    global repetitions
    repetitions += 1
    if repetitions % 8 == 0:
        countdown(LONG_BREAK_MIN * 60)
        title.config(text="Break", foreground=RED)
    elif repetitions % 2 == 0:
        countdown(SHORT_BREAK_MIN * 60)
        title.config(text="Short Break", foreground=RED)
    else:
        countdown(WORK_MIN * 60)
        title.config(text="Work", foreground=RED)
        mark = ""
        work_session = math.floor(repetitions / 2)
        for _ in range(work_session):
            mark += "X"
        check_mark.config(text=mark)


def reset_timer():
    canvas.itemconfig(timer_text, text="00:00")
    global repetitions
    repetitions = 0
    title.config(text="Stopped", foreground=PINK)


def cancel_timer():
    window.after_cancel(timer)
    reset_timer()


# UI
window = Tk()
window.title("Pomodoro")
window.config(padx=50, pady=50, background=YELLOW)

title = Label(text="Pomodoro Timer", font=(FONT, 16, "bold"), background=YELLOW, foreground=PINK)
title.grid(row=0, column=1)

image = PhotoImage(file="pomodoro.png")
canvas = Canvas(width=200, height=220, bg=YELLOW, highlightthickness=0)
canvas.create_image(100, 110, image=image)
timer_text = canvas.create_text(100, 100, text="00:00", font=(FONT, 16, "bold"))
canvas.grid(row=1, column=1)

start_btn = Button(text="Start", highlightthickness=0, command=start_timer)
start_btn.grid(column=0, row=2)

reset_btn = Button(text="Reset", highlightthickness=0, command=cancel_timer)
reset_btn.grid(column=2, row=2)
check_mark = Label(text="X", background=YELLOW, foreground=GREEN)
check_mark.grid(row=3, column=1)

window.mainloop()
