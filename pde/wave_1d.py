from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

FIGURES = Path(__file__).resolve().parent.parent / "figures"

                                  
nx = 100
nt = 400

t0 = 0
t_end = 4

L = 1
c = 1

dx = L/nx
dt = t_end/nt
r = (c* (dt/dx))**2

u = np.zeros((nt+1,nx+1))
x = np.linspace(0,L,nx+1)
t = np.linspace(0,t_end,nt+1)

#B.c's:

u[1:,-1] = 0
u[:,0] = 3 * np.cos(2*np.pi*t) * np.exp(-t)



for i in range(2,nt+1):
    for j in range(1, nx):
        u[i,j] = 2*u[i-1,j]- u[i-2,j] + r*(u[i-1,j+1]-2 * u[i-1,j]+ u[i-1,j-1])


fig1,ax1 = plt.subplots()
im = ax1.imshow(u,aspect = 'auto',origin = 'lower',extent = [0,L,0,t_end],cmap = 'inferno')
fig1.colorbar(im,ax = ax1, label = 'u(x,t)')
ax1.set_xlabel("x")
ax1.set_ylabel("t")
fig1.savefig(FIGURES / "wave_1d_heatmap.png", dpi=150, bbox_inches="tight")


fig, ax = plt.subplots()
line, = ax.plot(x, u[0, :])
ax.set_xlim(0, L)
ax.set_ylim(-6, 6)
ax.set_xlabel("x")
ax.set_ylabel("u(x, t)")

def update(i):
    line.set_ydata(u[i, :])
    ax.set_title(f"t = {t[i]:.2f}")

ani = FuncAnimation(fig, update, frames=nt + 1, interval=20)
ani.save(FIGURES / "wave_1d.gif", writer="pillow", fps=50)
plt.show()
