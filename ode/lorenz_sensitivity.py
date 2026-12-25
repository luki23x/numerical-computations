#same lorenz system with roh = 28, solved from two almost identical starting points

from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

FIGURES = Path(__file__).resolve().parent.parent / "figures"

dt = 0.01
t_end = 30
sigma = 10
roh = 28
beta = 8/3

nt = int(round(t_end/dt))
t = np.linspace(0,t_end,nt+1)


def solve(x0):
    x,y,z = np.zeros(nt+1),np.zeros(nt+1),np.zeros(nt+1)
    x[0],y[0],z[0] = x0,1,1
    for n in range(nt):
        x[n+1] = x[n] + dt * sigma*(y[n]-x[n])
        y[n+1] = y[n] + dt * (x[n]*(roh-z[n])-y[n])
        z[n+1] = z[n] + dt * (x[n]*y[n]-beta*z[n])
    return x


fig,ax = plt.subplots(figsize = (10,4))
ax.plot(t,solve(1),label = "start x = 1")
ax.plot(t,solve(1.000001),"--",label = "start x = 1.000001")
ax.set(xlabel = "t",ylabel = "x",xlim = (0,t_end),ylim = (-22,27))
ax.legend(loc = "upper left",ncol = 2)
fig.savefig(FIGURES / "lorenz_sensitivity.png", dpi=150, bbox_inches="tight")
plt.show()
