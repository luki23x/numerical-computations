from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np

FIGURES = Path(__file__).resolve().parent.parent / "figures"

node_x = 600
node_y = 600
n_iter = 100000
L = 1
R = 0.4
x = np.linspace(0,L,node_x+1)
y = np.linspace(0,L,node_y+1)

X,Y = np.meshgrid(x,y,indexing = "ij")

#polar coordinates:
r = np.sqrt((X-L/2)**2 + (Y-L/2)**2)
theta = np.arctan2(Y-L/2,X - L/2)
inside = r < R

#gaussian boundary function g(theta):
theta0 = np.pi/2   #position of the peak (top of the circle)
sigma = 0.4        #width in radians
dtheta = (theta - theta0 + np.pi) % (2*np.pi) - np.pi   #angular distance to the peak, wrapped to [-pi,pi)
g = np.exp(-dtheta**2 / (2*sigma**2))

u = np.where(inside,sigma/np.sqrt(2*np.pi),g)   #start at the average of g, converges faster than 0

#solver: 

for _ in range(n_iter):
    u[1:-1, 1:-1] = 0.25 * (u[2:, 1:-1] + u[:-2, 1:-1] + u[1:-1, 2:] + u[1:-1, :-2])
    u[~inside] = g[~inside]   #points outside the disk keep the boundary value

u_plot = np.where(inside,u,np.nan)   #only plot the disk

fig, ax = plt.subplots(subplot_kw={"projection": "3d"})
surf = ax.plot_surface(X, Y, u_plot, cmap="rainbow", edgecolor="none", vmin=0, vmax=1, rcount=node_x+1, ccount=node_y+1)

fig.colorbar(surf, shrink=0.6, aspect=10, label="u(x, y)")
ax.set(xlabel="x", ylabel="y", zlabel="u", title="2D Laplace Solution on a Disk")
ax.view_init(elev=30, azim=45)
fig.savefig(FIGURES / "laplace_2d_disk.png", dpi=150, bbox_inches="tight", pad_inches=0.3)


#same solution as a heatmap
fig1,ax1 = plt.subplots()
im = ax1.pcolormesh(X,Y,u_plot, cmap = 'rainbow', vmin=0, vmax=1)
fig1.colorbar(im,label = "u(x, y)")
ax1.set(xlabel = "x", ylabel = "y")
ax1.set_aspect("equal")
fig1.savefig(FIGURES / "laplace_2d_disk_heatmap.png", dpi=150, bbox_inches="tight")
plt.show()
