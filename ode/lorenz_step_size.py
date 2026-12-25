#same lorenz system with roh = 20, solved with two different time steps

from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

FIGURES = Path(__file__).resolve().parent.parent / "figures"

t_end = 50
sigma = 10
roh = 20
beta = 8/3


def solve(dt):
    nt = int(round(t_end/dt))
    x,y,z = np.zeros(nt+1),np.zeros(nt+1),np.zeros(nt+1)
    x[0],y[0],z[0] = 1,1,1
    for n in range(nt):
        x[n+1] = x[n] + dt * sigma*(y[n]-x[n])
        y[n+1] = y[n] + dt * (x[n]*(roh-z[n])-y[n])
        z[n+1] = z[n] + dt * (x[n]*y[n]-beta*z[n])
    return x,y,z


fig,axes = plt.subplots(1,2,figsize = (10,5),subplot_kw = {"projection": "3d"})
for ax,dt in zip(axes,[0.01,0.001]):
    ax.plot(*solve(dt),linewidth = 0.5)
    ax.set(xlim = (-17,17),ylim = (-21,21),zlim = (0,37),xlabel = "x",ylabel = "y",zlabel = "z",title = f"dt = {dt}")
fig.savefig(FIGURES / "lorenz_step_size.png", dpi=150, bbox_inches="tight", pad_inches=0.3)
plt.show()
