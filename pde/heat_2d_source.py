from pathlib import Path
import math
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

FIGURES = Path(__file__).resolve().parent.parent / "figures"

#square grid with nx & ny nodes

nx =100
ny =100

t0 = 0
tend = 1

alpha = 1
L = 1

dx = L /(nx-1)
dy = L/(ny-1)

# dt <= 1/(2*alpha(1/dx^2 + 1/dy^2)) (cfl condition)


dt = 0.4 / (alpha * (1/dx**2 + 1/dy**2))
nt = int(math.ceil((tend-t0)/dt))
dt = (tend-t0)/nt
u = np.zeros((nx,ny))
x = np.linspace(0,L,nx)
y = np.linspace(0,L,ny)
t = np.linspace(t0,tend,nt + 1)

rx,ry = alpha*dt/dx**2, alpha*dt/dy**2

#i.c: u = 0 everywhere

#b.c

u[0,:] = 0
u[-1,:] = 0
u[:,-1] = 0
u[:,0] = 0

n =0
save_every = 100
frames = [u.copy()]

#source, constant in time 
xs,ys = x[:,None], y[None,:]
f = 200*np.exp(-((xs - 0.25)**2 + (ys - 0.25)**2) / (2*0.05**2)) - 200 * np.exp(-((xs - 0.75)**2 + (ys - 0.75)**2) / (2*0.05**2))

for _ in range(nt):
    u_old = u.copy()

    #all interior nodes at once
    uxx = rx * (u_old[2:,1:-1] - 2*u_old[1:-1,1:-1] + u_old[:-2,1:-1])
    uyy = ry * (u_old[1:-1,2:] - 2*u_old[1:-1,1:-1] + u_old[1:-1,:-2])

    u[1:-1,1:-1] = u_old[1:-1,1:-1] + uxx + uyy + dt * f[1:-1,1:-1]
    n+=1
    if n % save_every == 0: 
        frames.append(u.copy())


fig1,ax1 = plt.subplots(subplot_kw = {"projection": "3d"})
X,Y = np.meshgrid(x,y)
surf1 = ax1.plot_surface(X,Y, frames[0].T,cmap ='inferno',vmin = -1, vmax = 1)
fig1.colorbar(surf1)
def update(k):
    ax1.clear()
    ax1.plot_surface(X,Y,frames[k].T,vmin = -1, vmax = 1,cmap = 'inferno')
    ax1.set_zlim(-1,1)
    ax1.set_xlabel("x")
    ax1.set_ylabel("y")
    ax1.set_title(f"t = {k*save_every*dt:.3f}")


#only animate up to t = 0.2, after that it has settled
ani = FuncAnimation(fig1, update, frames = 100, interval =50)
ani.save(FIGURES / "heat_2d_source.gif", writer="pillow", fps=20)
plt.show()
