"""
============================================================
  Math & Graph Calculator — Main Launcher
  Author  : Saksham Chamoli
  Year    : 2022 (original), 2025 (cleaned)
  Description:
    A Desmos-like real-time graph plotter and physics
    calculator built entirely in Python.
    Features:
      1. Real-time equation graph plotter (with sliders)
      2. Physics graph plotter (x, v, a via integration)
      3. Equations of motion solver (4 kinematic equations)
============================================================
"""

import sys
import os
from tkinter import *

import graph_plotter
import physics_plotter
import equations_of_motion

# ── Optional background image ────────────────────────────────
# Place an image named "background.jpg" in the assets/ folder.
# If not found, a solid colour background is used instead.
ASSETS_DIR  = os.path.join(os.path.dirname(__file__), "assets")
BG_IMAGE    = os.path.join(ASSETS_DIR, "background.jpg")
BG_COLOUR   = "#1397dd"

# ── Main Window ───────────────────────────────────────────────
root = Tk()
root.configure(bg=BG_COLOUR)
root.title("Math & Graph Calculator")
root.resizable(False, False)
root.geometry("700x540")

# ── Background image (optional) ───────────────────────────────
try:
    from PIL import ImageTk, Image
    if os.path.exists(BG_IMAGE):
        img_raw = Image.open(BG_IMAGE).resize((700, 540))
        bg_photo = ImageTk.PhotoImage(img_raw)
        Label(root, image=bg_photo).place(x=0, y=0)
except ImportError:
    pass  # Pillow not installed — solid colour fallback

# ── Border decorations ────────────────────────────────────────
Label(root, bg="black", padx=1,  pady=270).place(x=0,   y=0)
Label(root, bg="black", padx=5,  pady=270).place(x=665,  y=0)
Label(root, bg="black", pady=10, padx=300).place(x=34,   y=505)

# ── Title ─────────────────────────────────────────────────────
Label(
    root,
    text="───  Math & Graph Calculator  ───",
    font="times 28 bold",
    fg="white",
    bg="black"
).pack(pady=(0, 8))

# ── Buttons ───────────────────────────────────────────────────
btn_cfg = dict(padx=50, pady=20, bg="#FFFFFF", activebackground="red", font="times 14")

Button(root, text="📐  Equation of Motion Solver",
       command=lambda: equations_of_motion.open_solver(), **btn_cfg).pack(padx=20, pady=5)

Button(root, text="📈  Graph Plotter  (2 Variables)",
       command=lambda: graph_plotter.graph_plotter_full(), **btn_cfg).pack(padx=20, pady=5)

Button(root, text="⚛️   Physics Graph Plotter  (Integration)",
       command=lambda: physics_plotter.physics_graph(), **btn_cfg).pack(padx=20, pady=5)

Button(
    root, text="Exit",
    padx=5, pady=5,
    font="AgencyFB 12 bold",
    fg="white",
    command=lambda: (root.destroy(), sys.exit()),
    border=3,
    bg="black",
    activebackground="red"
).place(x=322, y=450)

root.mainloop()
