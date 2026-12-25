#governing equation: dx/dt = sigma(y-x), dy/dt = x(roh-z)-y, dz/dt = xy-beta*z

#discretized time derivatives:
# dx / dt ≈ (x_n+1 - x_n)/ dt

#discretized equations:
# x_n+1 = dt * sigma*(y_n-x_n) + x_n
# y_n+1 = dt * (x_n*(roh-z_n)-y_n) + y_n
# z_n+1 = dt * (x_n*y_n-beta*z_n) + z_n

from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

FIGURES = Path(__file__).resolve().parent.parent / "figures"

tn = 0
t_end = 50

dt = 1.e-2
xn,yn,zn = 1,1,1
x,y,z = [xn],[yn],[zn]
sigma = 10
roh = 28
beta = 8/3

frames= []
save_every = 2
n = 0
while tn < t_end:
    xn1 = dt * sigma*(yn-xn) + xn
    yn1 = dt * (xn*(roh -zn)-yn) + yn
    zn1 = dt * (xn*yn - beta*zn)+zn

    xn = xn1
    yn = yn1
    zn = zn1

    x.append(xn)
    y.append(yn)
    z.append(zn)
    
    n+=1
    if n % save_every == 0: 
        frames.append([xn,yn,zn])
    tn += dt
    

fig,ax = plt.subplots(subplot_kw = {"projection": "3d"})
ax.plot(x,y,z,linewidth = 0.5)
ax.set(xlabel = "x",ylabel = "y",zlabel = "z")
fig.savefig(FIGURES / "lorenz.png", dpi=150, bbox_inches="tight", pad_inches=0.3)

frames = np.array(frames) #one row per point: x,y,z

fig1,ax1 = plt.subplots(subplot_kw={"projection": "3d"})
line,= ax1.plot([],[],[],linewidth = 0.5)
ax1.set(xlim = (-22,22),ylim = (-30,30),zlim = (0,55),xlabel = "x",ylabel = "y",zlabel = "z")

def update(k):
    line.set_data_3d(*frames[:k+1].T)
    return line,


ani = FuncAnimation(fig1,update,frames = range(0,len(frames),10), interval = 50)
ani.save(FIGURES / "lorenz.gif", writer="pillow", fps=20)
plt.show()
