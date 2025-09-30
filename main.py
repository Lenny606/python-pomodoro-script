from tkinter import Tk, Canvas, PhotoImage
from tkinter import ttk
import math

# THEME / CONSTANTS
BACKGROUND = "#1e1e2e"       # base
SURFACE = "#181825"          # slightly darker for frames
ACCENT = "#89b4fa"           # blue accent
DANGER = "#f38ba8"           # red/pink
SUCCESS = "#a6e3a1"          # green
WARNING = "#f9e2af"          # yellow (for short break)
TEXT = "#cdd6f4"             # foreground text
FONT_FAMILY = "Segoe UI"
TIMER_FONT_FAMILY = "Segoe UI"
WORK_MIN = 25
SHORT_BREAK_MIN = 5
LONG_BREAK_MIN = 20

# LOGIC
repetitions = 0
timer = None


def countdown(count: int):
    """Update the countdown every second and transition phases when reaching 0."""
    count_min = math.floor(count / 60)
    count_sec = count % 60

    # Update timer text
    canvas.itemconfig(timer_text, text=f"{count_min}:{count_sec:02d}")

    if count < 0:
        # move immediately to next phase and do not schedule another tick
        start_timer()
        return

    global timer
    timer = window.after(1000, countdown, count - 1)


def start_timer():
    """Start or continue the Pomodoro cycle and update title styling per phase."""
    global repetitions
    repetitions += 1

    if repetitions % 8 == 0:
        # Long break
        set_title("Long Break", DANGER)
        countdown(LONG_BREAK_MIN * 60)
    elif repetitions % 2 == 0:
        # Short break
        set_title("Short Break", WARNING)
        countdown(SHORT_BREAK_MIN * 60)
    else:
        # Work session
        set_title("Focus", ACCENT)
        countdown(WORK_MIN * 60)
        # Update check marks to reflect completed work sessions
        work_sessions = math.floor(repetitions / 2)
        check_mark.configure(text=" ".join(["✔" for _ in range(work_sessions)]) or "")


def set_title(text: str, color: str):
    title.configure(text=text)
    # Update style color dynamically for title label
    style.configure("Title.TLabel", foreground=color)


def reset_timer():
    canvas.itemconfig(timer_text, text="00:00")
    global repetitions
    repetitions = 0
    set_title("Ready", ACCENT)
    check_mark.configure(text="")


def cancel_timer():
    global timer
    if timer is not None:
        try:
            window.after_cancel(timer)
        except Exception:
            pass
        finally:
            timer = None
    reset_timer()


# UI
window = Tk()
window.title("Pomodoro")
window.configure(padx=24, pady=24, background=BACKGROUND)

# ttk theme and styles
style = ttk.Style(window)
try:
    style.theme_use("clam")
except Exception:
    pass

# Base styles
style.configure(
    "TFrame",
    background=BACKGROUND,
)
style.configure(
    "Card.TFrame",
    background=SURFACE,
)
style.configure(
    "TLabel",
    background=BACKGROUND,
    foreground=TEXT,
    font=(FONT_FAMILY, 11)
)
style.configure(
    "Title.TLabel",
    background=BACKGROUND,
    foreground=ACCENT,
    font=(FONT_FAMILY, 18, "bold")
)
style.configure(
    "Muted.TLabel",
    background=BACKGROUND,
    foreground="#9aa2b1",
    font=(FONT_FAMILY, 10)
)
style.configure(
    "TButton",
    padding=(12, 6),
    background=SURFACE,
    foreground=TEXT,
    font=(FONT_FAMILY, 11, "semibold")
)
# Improve button hover/pressed states
style.map(
    "TButton",
    background=[("active", "#2a2b3c"), ("pressed", "#3a3b4c")],
    foreground=[("disabled", "#777777")]
)

# Root layout frames
root_frame = ttk.Frame(window, padding=0, style="TFrame")
root_frame.grid(row=0, column=0, sticky="nsew")
window.grid_columnconfigure(0, weight=1)
window.grid_rowconfigure(0, weight=1)

# Title
title = ttk.Label(root_frame, text="Pomodoro Timer", style="Title.TLabel")
title.grid(row=0, column=0, pady=(0, 12))

# Canvas card to hold image and timer
card = ttk.Frame(root_frame, padding=12, style="Card.TFrame")
card.grid(row=1, column=0, sticky="nsew")

image = PhotoImage(file="pomodoro.png")
canvas = Canvas(card, width=220, height=240, bg=SURFACE, highlightthickness=0)
canvas.grid(row=0, column=0)
canvas.create_image(110, 120, image=image)
# Larger timer text for readability
timer_text = canvas.create_text(110, 110, text="00:00", fill=TEXT, font=(TIMER_FONT_FAMILY, 28, "bold"))

# Controls
controls = ttk.Frame(root_frame, style="TFrame")
controls.grid(row=2, column=0, pady=12)

start_btn = ttk.Button(controls, text="Start", command=start_timer)
start_btn.grid(column=0, row=0, padx=(0, 8))

reset_btn = ttk.Button(controls, text="Reset", command=cancel_timer)
reset_btn.grid(column=1, row=0, padx=(8, 0))

check_mark = ttk.Label(root_frame, text="", style="Muted.TLabel")
check_mark.grid(row=3, column=0, pady=(8, 0))

# Start in Ready state
set_title("Ready", ACCENT)

window.mainloop()
