
import tkinter as tk
import math
import random

# ==========================================
# ATLAS - VIRTUAL DESKTOP ASSISTANT
# ==========================================

root = tk.Tk()
root.title("ATLAS - Virtual Desktop Assistant")
root.geometry("1000x650")
root.configure(bg="#030711")
root.resizable(False, False)

WIDTH = 1000
HEIGHT = 650

canvas = tk.Canvas(
    root,
    width=WIDTH,
    height=HEIGHT,
    bg="#030711",
    highlightthickness=0
)
canvas.pack(fill="both", expand=True)


# ==========================================
# COLORS
# ==========================================

BLUE = "#168BFF"
CYAN = "#00C8FF"
PURPLE = "#914BFF"
WHITE = "#F4F7FF"
MUTED = "#AAB9D4"
RED = "#FF315B"


# ==========================================
# HELPER: ROUNDED RECTANGLE
# ==========================================

def rounded_rectangle(x1, y1, x2, y2, radius=25, **kwargs):

    points = [
        x1 + radius, y1,
        x2 - radius, y1,
        x2, y1,
        x2, y1 + radius,
        x2, y2 - radius,
        x2, y2,
        x2 - radius, y2,
        x1 + radius, y2,
        x1, y2,
        x1, y2 - radius,
        x1, y1 + radius,
        x1, y1
    ]

    return canvas.create_polygon(
        points,
        smooth=True,
        splinesteps=24,
        **kwargs
    )


# ==========================================
# TOP HEADER
# ==========================================

canvas.create_text(
    35, 30,
    text="A",
    fill=CYAN,
    font=("Segoe UI", 25, "bold")
)

canvas.create_text(
    75, 30,
    text="ATLAS - Virtual Desktop Assistant",
    fill=WHITE,
    font=("Segoe UI", 12),
    anchor="w"
)


# ==========================================
# BACKGROUND WAVES
# ==========================================

def draw_background_waves():

    wave_colors = [
        "#071B3D",
        "#092C61",
        "#0753A0",
        "#087CCB",
        "#06366D"
    ]

    for layer, color in enumerate(wave_colors):

        points_left = []
        points_right = []

        for x in range(-20, 520, 20):

            y = (
                330
                + math.sin(x * 0.012 + layer) * 90
                + math.sin(x * 0.025) * 25
            )

            points_left.extend([x, y + layer * 12])

        for x in range(480, 1020, 20):

            y = (
                330
                + math.sin(x * 0.012 + layer) * 90
                + math.sin(x * 0.025) * 25
            )

            points_right.extend([x, y + layer * 12])

        canvas.create_line(
            *points_left,
            fill=color,
            width=2 + layer,
            smooth=True,
            splinesteps=24
        )

        canvas.create_line(
            *points_right,
            fill=color,
            width=2 + layer,
            smooth=True,
            splinesteps=24
        )


draw_background_waves()


# ==========================================
# BOTTOM BLUE GLOW
# ==========================================

for i in range(8):

    canvas.create_line(
        0, 635 + i,
        1000, 635 + i,
        fill="#061C40",
        width=2
    )


# ==========================================
# ATLAS LOGO
# ==========================================

# Glowing circular rings

for i in range(5):

    canvas.create_oval(
        420 - i * 3,
        75 - i * 3,
        580 + i * 3,
        235 + i * 3,
        outline="#073C85",
        width=1
    )

canvas.create_oval(
    425, 80, 575, 230,
    outline=CYAN,
    width=2
)

# ATLAS A logo

canvas.create_polygon(
    500, 110,
    455, 195,
    475, 195,
    500, 147,
    525, 195,
    545, 195,
    fill="#168BFF",
    outline=""
)

canvas.create_polygon(
    488, 178,
    512, 178,
    523, 190,
    499, 190,
    fill=CYAN,
    outline=""
)


# ==========================================
# MAIN TITLE
# ==========================================

canvas.create_text(
    500, 265,
    text="A T L A S",
    fill=WHITE,
    font=("Segoe UI", 29)
)

canvas.create_line(
    190, 265, 325, 265,
    fill="#1264B8",
    width=2
)

canvas.create_line(
    675, 265, 810, 265,
    fill="#1264B8",
    width=2
)

canvas.create_text(
    500, 300,
    text="V I R T U A L   D E S K T O P   A S S I S T A N T",
    fill="#D2DDF2",
    font=("Segoe UI", 10)
)


# ==========================================
# GREETING GLASS PANEL
# ==========================================

rounded_rectangle(
    285, 345, 715, 435,
    radius=42,
    fill="#09172F",
    outline="#268BFF",
    width=2
)

# Soft inner border

rounded_rectangle(
    291, 351, 709, 429,
    radius=38,
    fill="#0A1730",
    outline="#172E5B",
    width=1
)

# Voice icon

for i, height in enumerate([12, 24, 38, 24, 12]):

    x = 335 + i * 10

    canvas.create_line(
        x, 390 - height // 2,
        x, 390 + height // 2,
        fill=CYAN,
        width=4
    )

canvas.create_text(
    535, 375,
    text="Hello! I am ATLAS",
    fill=WHITE,
    font=("Segoe UI", 18, "bold")
)

canvas.create_text(
    535, 407,
    text="How can I help you today?",
    fill=MUTED,
    font=("Segoe UI", 14)
)


# ==========================================
# WAVEFORM
# ==========================================

bar_count = 41
bar_width = 5
gap = 13

start_x = 240
center_y = 480

wave_colors = [
    "#00C8FF",
    "#168BFF",
    "#347DFF",
    "#7856FF",
    "#A64DFF"
]

bars = []

for i in range(bar_count):

    x = start_x + i * gap

    bar = canvas.create_rectangle(
        x,
        center_y - 5,
        x + bar_width,
        center_y + 5,
        fill=wave_colors[min(i // 9, 4)],
        outline=""
    )

    bars.append(bar)


# ==========================================
# ANIMATE WAVEFORM
# ==========================================

phase = 0


def animate_wave():

    global phase

    phase += 0.13

    for i, bar in enumerate(bars):

        wave = math.sin(phase + i * 0.38)

        height = abs(wave) * 35 + random.randint(5, 15)

        x = start_x + i * gap

        canvas.coords(
            bar,
            x,
            center_y - height,
            x + bar_width,
            center_y + height
        )

    root.after(45, animate_wave)


# ==========================================
# STATUS
# ==========================================

status = canvas.create_text(
    500, 530,
    text="●  ATLAS IS READY",
    fill="#00C8FF",
    font=("Segoe UI", 10, "bold")
)


# ==========================================
# CALLBACKS
# ==========================================

pause_callback = None
resume_callback = None
exit_callback = None


def pause_ATLAS():

    canvas.itemconfig(
        status,
        text="●  ATLAS IS PAUSED",
        fill="#FFB347"
    )

    if pause_callback:
        pause_callback()


def resume_ATLAS():

    canvas.itemconfig(
        status,
        text="●  ATLAS IS READY",
        fill="#00C8FF"
    )

    if resume_callback:
        resume_callback()


def exit_ATLAS():

    if exit_callback:
        exit_callback()

    root.destroy()


# ==========================================
# BUTTONS
# ==========================================

def make_button(text, x, color, command):

    button = tk.Button(
        root,
        text=text,
        font=("Segoe UI", 12, "bold"),
        width=12,
        height=2,
        bg="#09172F",
        fg=color,
        activebackground="#10264A",
        activeforeground=WHITE,
        relief="flat",
        bd=0,
        highlightthickness=1,
        highlightbackground=color,
        cursor="hand2",
        command=command
    )

    button.place(
        x=x,
        y=565,
        width=150,
        height=52
    )

    return button


pause_button = make_button(
    "Ⅱ   Pause",
    270,
    BLUE,
    pause_ATLAS
)

resume_button = make_button(
    "▶   Resume",
    425,
    CYAN,
    resume_ATLAS
)

exit_button = make_button(
    "Exit",
    580,
    RED,
    exit_ATLAS
)


# ==========================================
# STATUS FUNCTIONS
# ==========================================

def set_listening():

    canvas.itemconfig(
        status,
        text="●  ATLAS IS LISTENING",
        fill=CYAN
    )


def set_paused():

    canvas.itemconfig(
        status,
        text="●  ATLAS IS PAUSED",
        fill="#FFB347"
    )


def set_ready():

    canvas.itemconfig(
        status,
        text="●  ATLAS IS READY",
        fill="#00FF88"
    )


# ==========================================
# START FRONTEND
# ==========================================

def start_frontend():

    animate_wave()
    root.mainloop()


if __name__ == "__main__":
    start_frontend()
