# mech-math-python

Small Python tools for the mathematics behind mechanical engineering —
linear algebra, ordinary differential equations, and control basics.
Built while preparing for graduate school in robotics / mechatronics in Japan.

機械工学の基礎数学（線形代数・常微分方程式・制御の基礎）を
Python で確かめるための小さなツール集です。

## Scripts

| Script | What it does |
| --- | --- |
| `determinant_inverse.py` | Determinant, rank and inverse of a matrix, with an `A @ A_inv = I` check |
| `eigenvalues.py` | Eigenvalues / eigenvectors, and the characteristic equation `det(A - λI) = 0` |
| `ode_plot.py` | Solves a second-order ODE with SymPy and plots the solution curve |

## Run

```bash
pip install -r requirements.txt
python determinant_inverse.py
python eigenvalues.py
python ode_plot.py
```

## Why

Hand calculation first, code second: every script here checks a result
that was worked out on paper. The same matrices show up later in robot
kinematics (Jacobians and their inverses), inertia tensors (eigenvalues
are the principal moments of inertia), and control (ODEs describe how a
system responds).
