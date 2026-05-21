"""
equations_of_motion.py
───────────────────────
Kinematic equations of motion solver.

Solves for any unknown variable given at least 3 known values
across all 4 equations of motion:
  1. v = u + at
  2. s = ut + ½at²
  3. v² = u² + 2as
  4. sₙ = u + a/2(2n−1)   [distance in nth second]

Variables:
  u  = initial velocity   (m/s)
  v  = final velocity     (m/s)
  a  = acceleration       (m/s²)
  t  = time               (s)
  s  = displacement       (m)
  n  = nth second

Author: Saksham Chamoli
"""

from tkinter import *
from tkinter import messagebox


# ── Warning dialogs ───────────────────────────────────────────
def _warn_negative_time():
    messagebox.showerror("Input Error",
        "Time cannot be negative. Please enter a positive value.")

def _warn_negative_result():
    messagebox.showerror("Result Error",
        "The calculated time is negative, which is not physical.\n"
        "Please check your input values.")

def _warn_invalid_number():
    messagebox.showerror("Input Error",
        "Invalid value. Please enter a real number.")

def _warn_need_more_variables():
    messagebox.showerror("Input Error",
        "At least 3 variables are required to solve for the unknown.\n"
        "Please fill in one more field.")

def _warn_too_many_variables():
    messagebox.showerror("Input Error",
        "Leave exactly one field empty — that is the variable to solve for.")

def _warn_complex_answer():
    messagebox.showerror("Result Error",
        "The answer involves complex numbers. Please adjust your input values.")


# ── Helper: safely parse float from entry, return None if empty ──
def _parse(entry_widget):
    val = entry_widget.get().strip()
    if val == "":
        return None, True   # (value, success)
    try:
        return float(val), True
    except ValueError:
        return None, False


def open_solver():
    """Open the equations of motion solver window."""

    root = Tk()
    root.geometry("915x400+400+150")
    root.title("Equations of Motion Solver")
    root.config(bg="#5effde")
    root.resizable(False, False)

    RESULT_ROW = 28
    BG = "#5effde"
    RESULT_BG  = "#9c89ff"
    BTN_BG     = "#A0E7E5"
    PROCESS_BG = "#F8D210"
    FONT_LABEL = "times 14"
    FONT_BTN   = "AgencyFB 12"
    FONT_RESULT = "times 18"

    def clear_result():
        Label(root, text=" " * 100, bg=BG, font=FONT_RESULT).grid(
            row=RESULT_ROW, column=0, columnspan=10)

    def show_result(text: str):
        Label(root, text=text, bg=RESULT_BG, font=FONT_RESULT).grid(
            row=RESULT_ROW, column=0, columnspan=10)

    def read_all():
        """Read all 6 entry widgets. Returns dict of values and a validity flag."""
        fields = {
            "u": e_u, "a": e_a, "v": e_v,
            "t": e_t, "s": e_s, "n": e_n
        }
        values, valid = {}, True
        for name, widget in fields.items():
            val, ok = _parse(widget)
            if not ok:
                _warn_invalid_number()
                return None, False
            values[name] = val
        return values, True

    def validate_time(val, name="t"):
        if val is not None and val <= 0:
            _warn_negative_time()
            return False
        return True

    # ── Equation 1: v = u + at ────────────────────────────────
    def solve_eq1():
        clear_result()
        vals, ok = read_all()
        if not ok:
            return
        u, a, v, t = vals["u"], vals["a"], vals["v"], vals["t"]
        if not validate_time(t):
            return
        if sum(x is None for x in [u, a, v, t]) == 0:
            _warn_too_many_variables()
            return
        filled = [x for x in [u, a, v, t] if x is not None]
        if len(filled) < 3:
            _warn_need_more_variables()
            return
        if v is None:
            show_result(f"Final velocity  v = {round(u + a * t, 4)} m/s")
        elif u is None:
            show_result(f"Initial velocity  u = {round(v - a * t, 4)} m/s")
        elif t is None:
            t_val = (v - u) / a
            if t_val < 0:
                _warn_negative_result()
            else:
                show_result(f"Time  t = {round(t_val, 4)} s")
        elif a is None:
            show_result(f"Acceleration  a = {round((v - u) / t, 4)} m/s²")

    # ── Equation 2: s = ut + ½at² ─────────────────────────────
    def solve_eq2():
        clear_result()
        vals, ok = read_all()
        if not ok:
            return
        u, a, t, s = vals["u"], vals["a"], vals["t"], vals["s"]
        if not validate_time(t):
            return
        if sum(x is None for x in [u, a, t, s]) == 0:
            _warn_too_many_variables()
            return
        if sum(x is not None for x in [u, a, t, s]) < 3:
            _warn_need_more_variables()
            return
        if s is None:
            show_result(f"Displacement  s = {round(u*t + 0.5*a*t**2, 4)} m")
        elif u is None:
            show_result(f"Initial velocity  u = {round((s - 0.5*a*t**2) / t, 4)} m/s")
        elif a is None:
            show_result(f"Acceleration  a = {round(2*(s - u*t) / t**2, 4)} m/s²")
        elif t is None:
            discriminant = u**2 + 2*a*s
            if discriminant < 0:
                _warn_complex_answer()
                return
            t1 = (-u + discriminant**0.5) / a
            t2 = (-u - discriminant**0.5) / a
            t_val = t1 if t1 > 0 else (t2 if t2 > 0 else None)
            if t_val is None:
                _warn_negative_result()
            else:
                show_result(f"Time  t = {round(t_val, 4)} s")

    # ── Equation 3: v² = u² + 2as ─────────────────────────────
    def solve_eq3():
        clear_result()
        vals, ok = read_all()
        if not ok:
            return
        u, a, v, s = vals["u"], vals["a"], vals["v"], vals["s"]
        if sum(x is None for x in [u, a, v, s]) == 0:
            _warn_too_many_variables()
            return
        if sum(x is not None for x in [u, a, v, s]) < 3:
            _warn_need_more_variables()
            return
        if v is None:
            disc = u**2 + 2*a*s
            if disc < 0:
                _warn_complex_answer()
            else:
                show_result(f"Final velocity  v = {round(disc**0.5, 4)} m/s")
        elif u is None:
            disc = v**2 - 2*a*s
            if disc < 0:
                _warn_complex_answer()
            else:
                show_result(f"Initial velocity  u = {round(disc**0.5, 4)} m/s")
        elif a is None:
            show_result(f"Acceleration  a = {round((v**2 - u**2) / (2*s), 4)} m/s²")
        elif s is None:
            show_result(f"Displacement  s = {round((v**2 - u**2) / (2*a), 4)} m")

    # ── Equation 4: sₙ = u + a/2(2n−1) ───────────────────────
    def solve_eq4():
        clear_result()
        vals, ok = read_all()
        if not ok:
            return
        u, a, s, n = vals["u"], vals["a"], vals["s"], vals["n"]
        if not validate_time(n, "n"):
            return
        if sum(x is None for x in [u, a, s, n]) == 0:
            _warn_too_many_variables()
            return
        if sum(x is not None for x in [u, a, s, n]) < 3:
            _warn_need_more_variables()
            return
        if s is None:
            show_result(f"Distance in nth second  sₙ = {round(u + (a/2)*(2*n - 1), 4)} m")
        elif u is None:
            show_result(f"Initial velocity  u = {round(s - (a/2)*(2*n - 1), 4)} m/s")
        elif a is None:
            show_result(f"Acceleration  a = {round((2*(s - u)) / (2*n - 1), 4)} m/s²")
        elif n is None:
            n_val = (2*(s - u) + a) / (2*a)
            if n_val <= 0:
                _warn_negative_result()
            else:
                show_result(f"nth second  n = {round(n_val, 4)} s")

    # ── Equation selector buttons ─────────────────────────────
    def select_eq(eq_num):
        """Enable/disable entries and set process button for selected equation."""
        solvers = {1: solve_eq1, 2: solve_eq2, 3: solve_eq3, 4: solve_eq4}
        buttons = {1: b1, 2: b2, 3: b3, 4: b4}

        for k, btn in buttons.items():
            btn.config(state=DISABLED if k == eq_num else NORMAL)

        clear_result()

        # Reset all entries to normal
        for e in [e_u, e_a, e_v, e_t, e_s, e_n]:
            e.config(state=NORMAL)

        # Disable irrelevant fields per equation
        if eq_num == 1:    # v=u+at   → no s, n
            e_s.config(state=DISABLED, disabledbackground="gray")
            e_n.config(state=DISABLED, disabledbackground="gray")
        elif eq_num == 2:  # s=ut+½at² → no v, n
            e_v.config(state=DISABLED, disabledbackground="gray")
            e_n.config(state=DISABLED, disabledbackground="gray")
        elif eq_num == 3:  # v²=u²+2as → no t, n
            e_t.config(state=DISABLED, disabledbackground="gray")
            e_n.config(state=DISABLED, disabledbackground="gray")
        elif eq_num == 4:  # sn=u+a/2(2n-1) → no v, t
            e_v.config(state=DISABLED, disabledbackground="gray")
            e_t.config(state=DISABLED, disabledbackground="gray")

        Button(root, text="Solve", padx=40, pady=20,
               font="AgencyFB 12 bold",
               command=solvers[eq_num],
               border=5, bg=PROCESS_BG,
               activebackground="green").grid(row=8, column=2, columnspan=10, rowspan=4)

    # ── Equation buttons ──────────────────────────────────────
    b1 = Button(root, text="Equation 1\nv = u + at",
                padx=20, pady=20, font=FONT_BTN, border=3, bg=BTN_BG,
                activebackground="yellow", command=lambda: select_eq(1))
    b1.grid(row=0, column=0)

    b2 = Button(root, text="Equation 2\ns = ut + ½at²",
                padx=20, pady=20, font=FONT_BTN, border=3, bg=BTN_BG,
                activebackground="yellow", command=lambda: select_eq(2))
    b2.grid(row=0, column=1)

    b3 = Button(root, text="Equation 3\nv² = u² + 2as",
                padx=20, pady=20, font=FONT_BTN, border=3, bg=BTN_BG,
                activebackground="yellow", command=lambda: select_eq(3))
    b3.grid(row=0, column=2)

    b4 = Button(root, text="Equation 4\nsₙ = u + a/2(2n−1)",
                padx=20, pady=20, font=FONT_BTN, border=3, bg=BTN_BG,
                activebackground="yellow", command=lambda: select_eq(4))
    b4.grid(row=0, column=3)

    # ── Variable entry fields ─────────────────────────────────
    fields = [
        ("u  (initial velocity, m/s)", "e_u"),
        ("a  (acceleration, m/s²)",    "e_a"),
        ("v  (final velocity, m/s)",   "e_v"),
        ("t  (time, s)",               "e_t"),
        ("s  (displacement, m)",       "e_s"),
        ("n  (nth second)",            "e_n"),
    ]
    entries = []
    for row_idx, (label_text, _) in enumerate(fields):
        Label(root, text=label_text, font=FONT_LABEL, bg=BG, width=25,
              anchor="w").grid(row=6 + row_idx * 2, column=0)
        e = Entry(root, font="Arial 13", width=12)
        e.grid(row=6 + row_idx * 2, column=1, pady=2)
        entries.append(e)

    e_u, e_a, e_v, e_t, e_s, e_n = entries

    Button(root, text="EXIT", padx=20, pady=10, fg="white",
           font="AgencyFB 12 bold", border=3, bg="red",
           command=root.destroy).grid(row=55, column=2, columnspan=10, rowspan=10)

    root.mainloop()


if __name__ == "__main__":
    open_solver()
