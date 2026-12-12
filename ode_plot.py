"""Solve a damped-oscillation ODE with SymPy and plot the solution.

y'' + 2y' + 5y = 0,  y(0) = 1, y'(0) = 0
The same equation shape describes a mass-spring-damper and, later,
how a robot joint settles after a move.
"""

import sympy as sp

x = sp.symbols("x", real=True)
y = sp.Function("y")

solution = sp.dsolve(
    sp.Eq(y(x).diff(x, 2) + 2 * y(x).diff(x) + 5 * y(x), 0),
    y(x),
    ics={y(0): 1, y(x).diff(x).subs(x, 0): 0},
)
print("y(x) =", solution.rhs)  # exp(-x) * (cos(2x) + sin(2x)/2)

sp.plot(solution.rhs, (x, 0, 6), title="y'' + 2y' + 5y = 0",
        xlabel="x", ylabel="y", show=False).save("ode_solution.png")
print("saved ode_solution.png")
