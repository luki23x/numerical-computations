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

conditions = [
    (x>=0) & (x <=1)
]
functions = [
    lambda x: 2* np.sin(x) - np.sin(2*x)
    
]

f = np.piecewise(x,conditions,functions) #boundary functions


#boundarys

u[0,:] = f            
u[:,0] = 0
u[100,:] =0
u[:,100] = 0





#solver: 

for _ in range(n_iter):
    u[1:-1, 1:-1] = 0.25 * (u[2:, 1:-1] + u[:-2, 1:-1] + u[1:-1, 2:] + u[1:-1, :-2])

X,Y = np.meshgrid(x,y)
fig, ax = plt.subplots(subplot_kw={"projection": "3d"})
surf = ax.plot_surface(X, Y, u, cmap="magma", edgecolor="none")

fig.colorbar(surf, shrink=0.6, aspect=10, label="u(x, y)")
ax.set(xlabel="x", ylabel="y", zlabel="u", title="2D Laplace Solution")
ax.view_init(elev=30, azim=45)  # Adjust viewing angle so both +100 and -100 edges are visible
plt.savefig(FIGURES / "laplace_2d.png", dpi=150, bbox_inches="tight")
plt.show()
