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
tend = 0.05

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

#source, constant in time
f = np.zeros((nx,ny))
for i in range(1,nx-1):
    for j in range(1,ny-1):
        f[i,j] = 200*np.exp(-((x[i] - 0.25)**2 + (y[j] - 0.25)**2) / (2*0.05**2))


#b.c

u[0,:] = 0
u[-1,:] = 0
u[:,-1] = 0
u[:,0] = 0

n =0
save_every = 25
frames = [u.copy()]
for _ in range(nt):
    u_old = u.copy()
    
    
    for i in range(1,nx-1):
        for j in range(1,ny-1): 
            
            uxx = rx * (u_old[i+1,j] - 2*u_old[i,j]+u_old[i-1,j]) 
            uyy = ry * (u_old[i,j+1] - 2*u_old[i,j]+u_old[i,j-1]) 
        
            u[i,j] = u_old[i,j] + uxx + uyy + dt*f[i,j]
    n+=1
    if n % save_every == 0: 
        frames.append(u.copy())


fig1,ax1 = plt.subplots(subplot_kw = {"projection": "3d"})
X,Y = np.meshgrid(x,y)
surf1 = ax1.plot_surface(X,Y, frames[0].T,cmap ='inferno',vmin = 0, vmax = 1)
fig1.colorbar(surf1)
def update(k):
    ax1.clear()
    ax1.plot_surface(X,Y,frames[k].T,vmin =0 , vmax = 1,cmap = 'inferno')
    ax1.set_zlim(0,1)
    ax1.set_xlabel("x")
    ax1.set_ylabel("y")
    ax1.set_title(f"t = {k*save_every*dt:.3f}")


ani = FuncAnimation(fig1, update, frames = len(frames), interval =50)
ani.save(FIGURES / "heat_2d_source.gif", writer="pillow", fps=20)
plt.show()
