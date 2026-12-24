from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

FIGURES = Path(__file__).resolve().parent.parent / "figures"

# Same problem as wave_1d.py, solved with two different time steps

nx = 100
t_end = 4
t_plot = 0.5

L = 1
c = 1

dx = L/nx
x = np.linspace(0,L,nx+1)


def boundary(t):
    return 3 * np.cos(2*np.pi*t) * np.exp(-t)


def solve(nt):
    dt = t_end/nt
    r = (c*dt/dx)**2
    t = np.linspace(0,t_end,nt+1)

    u = np.zeros((nt+1,nx+1))
    u[:,0] = boundary(t)

    for i in range(2,nt+1):
        for j in range(1,nx):
            u[i,j] = 2*u[i-1,j] - u[i-2,j] + r*(u[i-1,j+1] - 2*u[i-1,j] + u[i-1,j-1])
    return u


# before the first reflection the exact solution is the boundary signal, delayed by x/c
x_fine = np.linspace(0,L,2001)
exact = np.where(x_fine < c*t_plot, boundary(t_plot - x_fine/c), 0)

fig, axes = plt.subplots(1, 2, figsize=(11, 4), sharey=True)

for ax, nt in zip(axes, [400, 800]):
    u = solve(nt)
    i = round(t_plot*nt/t_end)
    ax.plot(x_fine, exact, color="lightgray", linewidth=4, label="exact")
    ax.plot(x, u[i,:], label="numerical")
    ax.set_title(f"nt = {nt},  c dt/dx = {c*t_end/nt/dx:.1f}")
    ax.set_xlabel("x")
    ax.legend()

axes[0].set_ylabel(f"u(x, t = {t_plot})")
fig.savefig(FIGURES / "wave_1d_dispersion.png", dpi=150, bbox_inches="tight")
plt.show()
