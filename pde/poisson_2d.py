from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

FIGURES = Path(__file__).resolve().parent.parent / "figures"

nx = 100
ny = 100
L = 1

n_iter = 10000

#square grid dx = dy = h 

h = L/(nx - 1)

x = np.linspace(0,L,nx)
y = np.linspace(0,L,ny)
u = np.zeros((nx,ny))

X,Y = np.meshgrid(x,y)
sigma = 0.1*L
f = np.exp(-((X - L/2)**2 + (Y - L/2)**2) / (2*sigma**2))

#solver: gauss-seidel for laplace(u) = f, u = 0 on all sides

for n in range(n_iter):
    for i in range(1,nx-1):
        for j in range(1,ny-1):
            u[i,j] = 0.25*(u[i-1,j] + u[i+1,j] + u[i,j-1] + u[i,j+1] -h**2 * f[i,j])


fig,ax = plt.subplots(subplot_kw = {"projection": "3d"})
surf = ax.plot_surface(X,Y,u,cmap = 'rainbow')
fig.colorbar(surf,shrink = 0.6,pad = 0.15,label = "u(x,y)")
ax.set(xlabel = "x",ylabel = "y")
fig.savefig(FIGURES / "poisson_2d.png", dpi=150, bbox_inches="tight", pad_inches=0.3)


fig1,ax1 = plt.subplots()
im = ax1.pcolormesh(X,Y,u,cmap = 'rainbow')
fig1.colorbar(im,label = "u(x,y)")
ax1.set_xlabel("x")
ax1.set_ylabel("y")
ax1.set_aspect("equal")
fig1.savefig(FIGURES / "poisson_2d_heatmap.png", dpi=150, bbox_inches="tight")
plt.show()
