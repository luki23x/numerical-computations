from pathlib import Path
import math
import matplotlib.pyplot as plt
import numpy as np

FIGURES = Path(__file__).resolve().parent.parent / "figures"

node_x = 100
node_y = 100
n_iter = 20000
x = np.linspace(0,1,101)
y = np.linspace(0,1,101)

u = np.zeros((node_x+1,node_y+1))

#boundarys

u[0,:] = 0
u[:,0] = 0
u[100,:] = np.sin(2*np.pi*x)
u[:,100] = np.sin(np.pi*y)





#solver: 

for _ in range(n_iter):
    u[1:-1, 1:-1] = 0.25 * (u[2:, 1:-1] + u[:-2, 1:-1] + u[1:-1, 2:] + u[1:-1, :-2])

X,Y = np.meshgrid(x,y)
fig, ax = plt.subplots(subplot_kw={"projection": "3d"})
surf = ax.plot_surface(X, Y, u, cmap="magma", edgecolor="none")

fig.colorbar(surf, shrink=0.6, aspect=10, label="u(x, y)")
ax.set(xlabel="x", ylabel="y", zlabel="u", title="2D Laplace Solution")
ax.view_init(elev=30, azim=45)
plt.savefig(FIGURES / "laplace_2d.png", dpi=150, bbox_inches="tight", pad_inches=0.3)


#same solution as a heatmap
fig1,ax1 = plt.subplots()
im = ax1.pcolormesh(X,Y,u, cmap = 'rainbow')
fig1.colorbar(im,label = "u(x, y)")
ax1.set(xlabel = "x", ylabel = "y")
fig1.savefig(FIGURES / "laplace_2d_heatmap.png", dpi=150, bbox_inches="tight")
plt.show()
