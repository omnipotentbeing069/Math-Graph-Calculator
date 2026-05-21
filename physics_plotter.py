"""
physics_plotter.py
──────────────────
Physics graph plotter using symbolic integration and differentiation.

Enter any one of: displacement x(t), velocity v(t), or acceleration a(t)
as a function of time. The tool automatically computes the other two using
SymPy, then plots all three on a single graph.

Author: Saksham Chamoli
"""

import sympy as smp
import numpy as np
import matplotlib
import matplotlib.pyplot as plt
import tkinter as tk
from tkinter import Entry, Label, Button, END, DISABLED, NORMAL

matplotlib.use("TkAgg")

# ── Colours ───────────────────────────────────────────────────
BG_COLOUR      = "#90E39A"
LABEL_BG       = "#202C39"
LABEL_FG       = "white"
BTN_X_BG       = "orange"
BTN_V_BG       = "white"
BTN_A_BG       = "green"
BTN_ENTER_BG   = "#6e8387"
BTN_FIRST_BG   = "#F29559"

TRIG_AND_LOG = ["sin", "cos", "tan", "log", "cosec", "sec", "cot"]

# Shared state for which function type was entered
_selected_type = ""


def _sympy_trig_replace(expression: str) -> str:
    """Replace trig/log names with sympy-prefixed versions."""
    for fn in TRIG_AND_LOG[:4]:
        expression = expression.replace(fn, f"smp.{fn}")
    for i, fn in enumerate(TRIG_AND_LOG[4:], start=4):
        base = TRIG_AND_LOG[i - 4]
        expression = expression.replace(fn, f"1/smp.{base}")
    return expression


def _numpy_trig_replace(expression: str) -> str:
    """Replace trig/log names with numpy-prefixed versions."""
    for fn in TRIG_AND_LOG[:4]:
        expression = expression.replace(fn, f"np.{fn}")
    for i, fn in enumerate(TRIG_AND_LOG[4:], start=4):
        base = TRIG_AND_LOG[i - 4]
        expression = expression.replace(fn, f"1/np.{base}")
    return expression


def physics_graph():
    """
    Open the physics graph plotter window.
    Enter x(t), v(t), or a(t) and the tool plots all three.
    """
    global _selected_type
    graph_count = 1

    app = tk.Tk()
    app.config(bg=BG_COLOUR)
    app.geometry("895x380+440+150")
    app.resizable(False, False)
    app.title("Physics Graph Plotter  —  x(t) / v(t) / a(t)")

    t_sym = smp.symbols("t", real=True)

    def integrate_sym(expr):
        return smp.integrate(expr, t_sym)

    def differentiate_sym(expr):
        return (expr + t_sym * 0).diff(t_sym)

    # ── Button callbacks ──────────────────────────────────────
    def reset_for_new_function():
        """Re-enable type-selection buttons after plotting."""
        fn_entry.insert(END, "")
        fn_entry.config(state=DISABLED)
        x_btn.config(state=NORMAL,  bg=BTN_X_BG)
        v_btn.config(state=NORMAL,  bg=BTN_V_BG)
        a_btn.config(state=NORMAL,  bg=BTN_A_BG)
        init_v_entry.config(state=NORMAL)
        init_a_entry.config(state=NORMAL)

    def select_type(func_type: str):
        """Called when user selects x, v, or a button."""
        global _selected_type
        _selected_type = func_type

        x_btn.config(state=DISABLED, bg="seashell2")
        v_btn.config(state=DISABLED, bg="seashell2")
        a_btn.config(state=DISABLED, bg="seashell2")
        plot_btn.config(state=NORMAL, bg=BTN_ENTER_BG)
        fn_entry.config(state=NORMAL)

        if func_type == "x":
            init_v_entry.config(state=DISABLED)
            init_a_entry.config(state=DISABLED)
        elif func_type == "v":
            init_a_entry.config(state=DISABLED)

    def parse_initial(entry_widget, default=0):
        """Safely read an initial condition entry widget."""
        val = entry_widget.get().strip()
        if val == "":
            return default, True
        try:
            return float(val), True
        except ValueError:
            return None, False

    def plot_physics():
        """Build and display x/v/a graphs."""
        nonlocal graph_count
        plot_btn.config(state=DISABLED, bg="seashell2")
        fn_entry.config(state=DISABLED)

        t_sym = smp.symbols("t", real=True)
        raw   = fn_entry.get().strip()

        # Replace trig with sympy versions for symbolic work
        raw_sym = _sympy_trig_replace(raw)

        init_x, ok_x = parse_initial(init_x_entry)
        init_v, ok_v = parse_initial(init_v_entry)
        init_a, ok_a = parse_initial(init_a_entry)

        if not (ok_x and ok_v and ok_a):
            Label(app, text="⚠ Invalid initial condition", bg="red", fg="white").place(x=300, y=280)
            return

        # Compute x, v, a symbolically
        if _selected_type == "x":
            x_expr = eval(raw_sym) + init_x
            v_expr = differentiate_sym(x_expr) + init_v
            a_expr = differentiate_sym(v_expr) + init_a
            title_label = "Displacement"
        elif _selected_type == "v":
            v_expr = eval(raw_sym) + init_v
            a_expr = differentiate_sym(v_expr) + init_a
            x_expr = integrate_sym(v_expr) + init_x
            title_label = "Velocity"
        else:
            a_expr = eval(raw_sym) + init_a
            v_expr = integrate_sym(a_expr) + init_v
            x_expr = integrate_sym(v_expr) + init_x
            title_label = "Acceleration"

        # Save latex strings before converting to numpy
        x_latex = str(x_expr)
        v_latex = str(v_expr)
        a_latex = str(a_expr)

        # Convert to numpy-evaluable strings
        x_np = _numpy_trig_replace(str(x_expr))
        v_np = _numpy_trig_replace(str(v_expr))
        a_np = _numpy_trig_replace(str(a_expr))

        t = np.linspace(0, 100, 10_000)

        try:
            x_vals = eval(x_np) + t * 0
            v_vals = eval(v_np) + t * 0
            a_vals = eval(a_np) + t * 0
        except Exception as err:
            Label(app, text=f"⚠ Plotting error: {err}", bg="red", fg="white", wraplength=300).place(x=200, y=280)
            return

        plt.ion()
        fig, ax = plt.subplots()
        ax.plot(t, x_vals, label=f"x(t) = ${smp.latex(smp.simplify(x_latex))}$")
        ax.plot(t, v_vals, label=f"v(t) = ${smp.latex(smp.simplify(v_latex))}$")
        ax.plot(t, a_vals, label=f"a(t) = ${smp.latex(smp.simplify(a_latex))}$")

        ax.legend(loc="upper right")
        fig.canvas.manager.set_window_title(f"Physics Graph {graph_count}")

        for spine, pos in [("left", "zero"), ("bottom", "zero")]:
            ax.spines[spine].set_position(pos)
        ax.spines["right"].set_color("none")
        ax.spines["top"].set_color("none")
        ax.xaxis.set_ticks_position("bottom")
        ax.yaxis.set_ticks_position("left")

        plt.title(f"{title_label}:  ${smp.latex(smp.simplify(fn_entry.get()))}$")
        plt.xlim(0, 10)
        plt.ylim(-5, 5)
        plt.grid(True)
        plt.xlabel("time  t")
        plt.show()

        graph_count += 1

    # ── UI Layout ─────────────────────────────────────────────
    Button(
        app,
        text="➕  Plot Another Function",
        command=reset_for_new_function,
        bg=BTN_FIRST_BG, bd=14,
        font=("ArialBlack", 18, "bold")
    ).place(x=292, y=12)

    x_btn = Button(app, bd=6, bg=BTN_X_BG, font=("Arial", 11, "bold"), width=31,
                   text="Enter  x(t)  —  Displacement as f(t)",
                   command=lambda: select_type("x"))
    x_btn.place(x=0, y=92)

    v_btn = Button(app, bd=6, bg=BTN_V_BG, font=("Arial", 11, "bold"), width=31,
                   text="Enter  v(t)  —  Velocity as f(t)",
                   command=lambda: select_type("v"))
    v_btn.place(x=298, y=92)

    a_btn = Button(app, bd=6, bg=BTN_A_BG, fg="white", font=("Arial", 11, "bold"), width=31,
                   text="Enter  a(t)  —  Acceleration as f(t)",
                   command=lambda: select_type("a"))
    a_btn.place(x=597, y=92)

    Label(app, relief="solid", bg=LABEL_BG, fg=LABEL_FG,
          padx=5, pady=5, font=("Arial", 12, "bold"),
          text="Enter function").place(x=230, y=165)

    fn_entry = Entry(app, font=("Arial", 16), width=25)
    fn_entry.place(x=360, y=167)

    # Initial conditions
    for text, x_pos in [("Initial position  x₀", 20), ("Initial velocity  v₀", 300), ("Initial acceleration  a₀", 583)]:
        Label(app, text=text, relief="solid", fg=LABEL_FG, bg=LABEL_BG,
              font=("Arial", 11, "bold"), padx=5, pady=5).place(x=x_pos, y=230)

    init_x_entry = Entry(app, font=("Arial", 15), width=9)
    init_x_entry.insert(END, "0")
    init_x_entry.place(x=180, y=232)

    init_v_entry = Entry(app, font=("Arial", 15), width=9)
    init_v_entry.insert(END, "0")
    init_v_entry.place(x=460, y=232)

    init_a_entry = Entry(app, font=("Arial", 15), width=9)
    init_a_entry.insert(END, "0")
    init_a_entry.place(x=775, y=232)

    plot_btn = Button(app, text="Plot Graph", bg=BTN_ENTER_BG,
                      font=("Arial Rounded MT Bold", 15, "bold"),
                      bd=8, command=plot_physics)
    plot_btn.place(x=380, y=295)

    fn_entry.config(state=DISABLED)
    plot_btn.config(state=DISABLED, bg="seashell2")

    def close_all():
        plt.close("all")
        app.destroy()

    app.protocol("WM_DELETE_WINDOW", close_all)
    app.mainloop()


if __name__ == "__main__":
    physics_graph()
