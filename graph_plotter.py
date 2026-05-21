"""
graph_plotter.py
────────────────
Real-time equation graph plotter — like Desmos, built in Python.

Features:
  - Plot any mathematical equation in x and y
  - Auto-detects extra variables and creates live sliders
  - Supports: sin, cos, tan, log, sqrt, exp, abs, pi
  - Up to 11 simultaneous equations on separate graphs
  - Live parameter sliders in a separate scrollable window

Author: Saksham Chamoli
"""

import tkinter as tk
from tkinter import ttk, Label, Button, HORIZONTAL, END, DISABLED, NORMAL
import matplotlib.pyplot as plt
import numpy as np
import sympy as smp


# ── Constants ─────────────────────────────────────────────────
TRIG_FUNCTIONS     = ["sin", "cos", "tan", "cosec", "sec", "cot"]
INV_TRIG_FUNCTIONS = ["asin", "acos", "atan", "acosec", "asec", "acot"]
MATH_SYMBOLS       = ["+", "-", "*", "/", "**", "(", ")", " ", "="]
RESERVED_WORDS     = ["log", "abs", "exp", "sqrt", "x", "y"]

WINDOW_BG   = "#80CFA9"
SLIDER_BG   = "yellow"
BTN_ENTER   = "#0F5257"
BTN_CLOSE   = "#F96E46"
ENTRY_BG    = "#EBEFBF"
GRAPH_COLOR = "#6CB4EE"


def _disable_event():
    """Prevent slider window from being closed by user."""
    pass


def _scroll_config(canvas):
    canvas.configure(scrollregion=canvas.bbox("all"))


def _tokenise(expression: str) -> list:
    """Split a mathematical expression string into tokens."""
    tokens = []
    current = ""
    for ch in expression:
        if ch in MATH_SYMBOLS:
            if current:
                tokens.append(current)
            if ch != " ":
                tokens.append(ch)
            current = ""
        else:
            current += ch
    if current:
        tokens.append(current)

    # Replace 'mod' with 'abs'
    return ["abs" if t == "mod" else t for t in tokens]


def _detect_variables(tokens: list) -> list:
    """Find unknown variable names in a tokenised equation."""
    variables = []
    for token in tokens:
        try:
            float(token)
            is_number = True
        except ValueError:
            is_number = False

        if (token not in MATH_SYMBOLS + ["x", "y"] + TRIG_FUNCTIONS
                and token not in RESERVED_WORDS
                and not token.isdecimal()
                and not is_number
                and token not in variables):
            variables.append(token)
    return variables


def graph_plotter_full():
    """
    Open the real-time graph plotter window.
    Supports up to 11 simultaneous equations with live parameter sliders.
    """
    spacing_counter = 1
    equation_count  = 1

    # ── Main plot window ──────────────────────────────────────
    plotter_win = tk.Tk()
    plotter_win.resizable(False, False)
    plotter_win.title("Graph Plotter")
    plotter_win.configure(bg=WINDOW_BG)
    plotter_win.geometry("690x680+650+15")

    # ── Slider window (scrollable) ────────────────────────────
    slider_win = tk.Tk()
    slider_win.title("Parameter Sliders")
    slider_win.protocol("WM_DELETE_WINDOW", _disable_event)
    slider_win.resizable(True, False)
    slider_win.geometry("400x400+240+250")

    canvas  = tk.Canvas(slider_win, borderwidth=0, background=SLIDER_BG)
    frame   = tk.Frame(canvas, background=SLIDER_BG)
    scrollbar = tk.Scrollbar(slider_win, orient="vertical", command=canvas.yview)
    canvas.configure(yscrollcommand=scrollbar.set)
    canvas.config(bg=SLIDER_BG)
    scrollbar.pack(side="right", fill="y")
    canvas.pack(side="left", fill="both", expand=True)
    canvas.create_window((4, 4), window=frame, anchor="nw")
    frame.bind("<Configure>", lambda e: _scroll_config(canvas))

    def close_all():
        plt.close("all")
        plotter_win.destroy()
        try:
            slider_win.destroy()
        except Exception:
            pass

    plotter_win.protocol("WM_DELETE_WINDOW", close_all)

    # ── Core plotting logic ───────────────────────────────────
    def plot_equation(raw_equation: str):
        nonlocal equation_count, spacing_counter

        # Normalise: ensure equation has '='
        display_eq = raw_equation
        if "=" not in raw_equation:
            raw_equation += "=y"

        tokens = _tokenise(list(raw_equation))
        variables = _detect_variables(tokens)

        # SymPy symbols
        x, y, pi = smp.symbols("x y pi", real=True)
        var_syms  = [smp.symbols(v) for v in variables]

        # Replace variable names with sympy references in token list
        for idx, var in enumerate(variables):
            tokens = [f"var_syms[{idx}]" if t == var else t for t in tokens]

        # Replace trig/math functions with sympy versions
        for i, token in enumerate(tokens):
            if token in TRIG_FUNCTIONS[:3] or token in ["log", "sqrt", "exp"]:
                tokens[i] = f"smp.{token}"
            elif token in TRIG_FUNCTIONS[3:]:
                tokens[i] = f"1/smp.{token}"
            elif token in INV_TRIG_FUNCTIONS[:3]:
                tokens[i] = f"math.{token}"

        try:
            sides  = "".join(tokens).split("=")
            lhs, rhs = sides[0], sides[1]

            is_x_equation = "y" not in tokens
            if is_x_equation:
                solved = smp.solve(smp.Eq(eval(lhs), eval(rhs)), x)
            else:
                solved = smp.solve(smp.Eq(eval(lhs), eval(rhs)), y)

            # Filter out complex solutions
            solved = [str(s) for s in solved if "I" not in str(s)]

            # Convert solved expressions back to numpy-evaluable tokens
            def to_numpy_tokens(expr_str: str) -> list:
                toks = _tokenise(list(expr_str))
                for i, t in enumerate(toks):
                    if t in TRIG_FUNCTIONS[:3] or t in ["log", "sqrt", "exp"]:
                        toks[i] = f"np.{t}"
                    elif t in TRIG_FUNCTIONS[3:]:
                        toks[i] = f"1/np.{t}"
                    elif t in INV_TRIG_FUNCTIONS[:3]:
                        toks[i] = f"np.arc{t[1:]}"
                    elif t == "pi":
                        toks[i] = "3.141592653589793"
                    elif t == "Abs":
                        toks[i] = "abs"
                return toks

            all_numpy_exprs = [to_numpy_tokens(s) for s in solved]
            param_values    = [1.0] * len(variables)

            def substitute_params(vals):
                result = [expr.copy() for expr in all_numpy_exprs]
                for v_idx, val in enumerate(vals):
                    for expr in result:
                        for j, tok in enumerate(expr):
                            if tok == variables[v_idx]:
                                expr[j] = str(val)
                return result

            # ── Live slider callback ───────────────────────────
            def on_slider_change(_event, sliders=None):
                nonlocal param_values
                if sliders:
                    param_values = [s.get() for s in sliders]
                current_exprs = substitute_params(param_values)
                for i, expr in enumerate(current_exprs):
                    expr_str = "".join(expr).replace("Abs", "abs")
                    try:
                        if is_x_equation:
                            graph_lines[i].set_xdata(eval(expr_str))
                        else:
                            graph_lines[i].set_ydata(eval(expr_str))
                    except Exception:
                        pass
                fig.canvas.draw_idle()

            # ── Create matplotlib figure ───────────────────────
            x_vals = np.linspace(-1000, 1000, 1_000_000)
            plt.ion()
            fig, ax = plt.subplots()
            graph_lines = []

            initial_exprs = substitute_params(param_values)
            for expr in initial_exprs:
                expr_str = "".join(expr).replace("Abs", "abs")
                try:
                    if is_x_equation:
                        line, = ax.plot(eval(expr_str) + 0 * x_vals, x_vals)
                    else:
                        line, = ax.plot(x_vals, eval(expr_str) + 0 * x_vals)
                    line.set_color(GRAPH_COLOR)
                    graph_lines.append(line)
                except Exception:
                    pass

            plt.xlim(-10, 10)
            plt.ylim(-10, 10)
            plt.grid(True)
            plt.xlabel("x")
            plt.ylabel("y")

            try:
                plt.title(f"$y = {smp.latex(smp.simplify(display_eq))}$")
            except Exception:
                parts = display_eq.split("=")
                try:
                    plt.title(f"${smp.latex(smp.simplify(parts[0]))} = {smp.latex(smp.simplify(parts[1]))}$")
                except Exception:
                    plt.title(f"Equation {equation_count}")

            fig.canvas.manager.set_window_title(f"Graph {equation_count}")

            # Style axes through origin
            for spine, pos in [('left', 'zero'), ('bottom', 'zero')]:
                ax.spines[spine].set_position(pos)
            ax.spines['right'].set_color('none')
            ax.spines['top'].set_color('none')
            ax.xaxis.set_ticks_position('bottom')
            ax.yaxis.set_ticks_position('left')

            # ── Create sliders for any extra variables ─────────
            sliders = []
            if variables:
                Label(
                    frame,
                    text=f"Sliders — equation: {display_eq}",
                    font="Arial 13 bold",
                    bg=SLIDER_BG,
                    wraplength=350
                ).pack(pady=(6, 0))

            for i, var_name in enumerate(variables):
                Label(frame, text=var_name, font="Arial 12 bold", bg=SLIDER_BG).pack()
                slider = tk.Scale(
                    frame,
                    from_=-10, to=10,
                    resolution=0.1,
                    length=370,
                    orient=HORIZONTAL,
                    relief="solid",
                    command=lambda e, sl=None: on_slider_change(e, sliders)
                )
                slider.pack()
                slider.set(param_values[i])
                sliders.append(slider)

            # Re-bind with actual slider list
            for slider in sliders:
                slider.config(command=lambda e: on_slider_change(e, sliders))

        except Exception:
            Label(
                plotter_win,
                text="⚠ Invalid input",
                bg="red",
                fg="white",
                font="Arial 10"
            ).place(x=590, y=(spacing_counter + 2.5) / 2 * 48)

        equation_count  += 1
        spacing_counter += 2

    # ── Add equation input row ────────────────────────────────
    def add_equation_row():
        nonlocal spacing_counter, close_btn
        eq_number = (spacing_counter + 1) // 2
        y_pos = (spacing_counter + 2.5) / 2 * 48

        Label(
            plotter_win,
            text=f" Equation {eq_number} ",
            pady=3, font=15,
            relief="solid",
            bg=ENTRY_BG
        ).place(x=75, y=y_pos - 2)

        entry = ttk.Entry(plotter_win, font="Arial", width=27)
        entry.place(x=230, y=y_pos + 1)

        def submit():
            val = entry.get()
            entry.config(state=DISABLED)
            enter_btn.config(bg="seashell2", state=DISABLED)
            plot_equation(val)

        enter_btn = Button(
            plotter_win,
            text=" Plot ",
            font="CalibriLight 12 bold",
            bg=BTN_ENTER, fg="white", bd=6,
            command=submit
        )
        enter_btn.place(x=510, y=y_pos - 8)
        spacing_counter += 2

        close_btn.place(x=310, y=(spacing_counter + 2.3) / 2 * 48)

    # ── Header & close button ─────────────────────────────────
    Label(
        plotter_win,
        text="Graph Plotter",
        font="CalibriLight 20 bold",
        bg="#0F5257", fg="white",
        relief="solid", padx=50, pady=10
    ).place(x=215, y=8)

    close_btn = Button(
        plotter_win,
        text="Close All",
        fg="black",
        font="CalibriLight 15 bold",
        bg=BTN_CLOSE, bd=10,
        command=close_all
    )

    for _ in range(11):
        add_equation_row()

    spacing_counter = 1
    slider_win.mainloop()
    plotter_win.mainloop()


if __name__ == "__main__":
    graph_plotter_full()
