# Math & Graph Calculator 📐📈

A Python-based desktop mathematics toolkit — inspired by Desmos — built entirely from scratch using Tkinter, Matplotlib, SymPy, and NumPy.

Originally written in **2022** as a self-driven project.

---

## ✨ Features

### 1. 📈 Real-Time Graph Plotter
Plot any mathematical equation in `x` and `y` with live interactive sliders.

- Enter equations like `y = sin(x)`, `x**2 + y**2 = 25`, `y = a*sin(b*x + c)`
- Automatically detects extra parameters (e.g. `a`, `b`, `c`) and creates **live sliders**
- Adjust sliders to see the graph update in real time — just like Desmos
- Supports: `sin`, `cos`, `tan`, `log`, `sqrt`, `exp`, `abs`, `pi`
- Plot up to **11 equations simultaneously** on separate graph windows
- Equations are parsed and solved symbolically using SymPy, then plotted with NumPy

### 2. ⚛️ Physics Graph Plotter (Integration / Differentiation)
Enter any one kinematic function of time and get all three plotted automatically.

- Input: `x(t)`, `v(t)`, or `a(t)` as a function of time
- Auto-computes the other two using symbolic **integration/differentiation** (SymPy)
- Plots displacement, velocity, and acceleration on the same graph
- Set initial conditions (x₀, v₀, a₀)
- Supports trig functions and other expressions in `t`

### 3. 📐 Equations of Motion Solver
Solve any of the 4 kinematic equations for an unknown variable.

| # | Equation               | Solves for       |
|---|------------------------|------------------|
| 1 | v = u + at             | v, u, a, or t    |
| 2 | s = ut + ½at²          | s, u, a, or t    |
| 3 | v² = u² + 2as          | v, u, a, or s    |
| 4 | sₙ = u + a/2(2n−1)     | sₙ, u, a, or n   |

Enter any 3 known values, leave one blank, and click **Solve**.

---

## 🖼️ Screenshots

> Add screenshots of the application here after running it.
> Place images in the `assets/` folder.

---

## 🚀 Getting Started

### Prerequisites
- Python 3.8 or higher
- pip

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/your_username/Math-Graph-Calculator.git
cd Math-Graph-Calculator

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the app
python main.py
```

> **Note:** Tkinter is included with standard Python on Windows and most Linux systems.
> On Ubuntu/Debian: `sudo apt-get install python3-tk`

---

## 📁 Project Structure

```
Math-Graph-Calculator/
├── main.py                    ← Main launcher window
├── graph_plotter.py           ← Real-time equation graph plotter
├── physics_plotter.py         ← Physics graph plotter (x/v/a)
├── equations_of_motion.py     ← Kinematic equations solver
├── requirements.txt
├── assets/
│   └── background.jpg         ← Optional background image (place here)
├── README.md
└── LICENSE
```

---

## 🔧 How the Graph Plotter Works

```
User Input: "y = a*sin(b*x)"
     │
     ▼
SymPy parses and solves for y symbolically
     │
     ▼
Extra variables detected: ["a", "b"]
     │
     ▼
Slider window created with sliders for a and b
     │
     ▼
NumPy evaluates the expression over x ∈ [-1000, 1000]
     │
     ▼
Matplotlib plots the result
     │
     ▼
Slider moved → NumPy re-evaluates → graph updates live
```

---

## 📦 Dependencies

| Library    | Purpose                          |
|------------|----------------------------------|
| `numpy`    | Numerical evaluation of expressions |
| `matplotlib` | Graph rendering               |
| `sympy`    | Symbolic math (solve, differentiate, integrate, LaTeX) |
| `tkinter`  | GUI (built into Python standard library) |
| `Pillow`   | Background image loading (optional) |

---

## 💡 Example Inputs — Graph Plotter

| Input                  | What it plots                        |
|------------------------|--------------------------------------|
| `y = sin(x)`           | Sine wave                            |
| `x**2 + y**2 = 25`     | Circle of radius 5                   |
| `y = a*x + b`          | Line with sliders for slope `a` and intercept `b` |
| `y = sin(a*x + b)`     | Sine wave with frequency and phase sliders |
| `y = x**3 - 3*x`       | Cubic curve                          |
| `y = log(x)`           | Natural logarithm                    |

---

## 📄 License

MIT License — see [LICENSE](LICENSE)

---

## 👤 Author

**Saksham Chamoli**
B.Tech ECE — College of Technology, GBPUAT Pantnagar
[LinkedIn](https://www.linkedin.com/in/saksham-chamoli-1a7945333/) | [GitHub](https://github.com/your_username)

> *This project was built in 2022 as a self-driven exploration of symbolic mathematics and GUI programming in Python — with zero tutorials, just documentation.*
