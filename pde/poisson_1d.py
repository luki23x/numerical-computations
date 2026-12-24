from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
import math

FIGURES = Path(__file__).resolve().parent.parent / "figures"

nodes_h = 1000
a,b = 0,10 #interval
k = np.zeros((nodes_h,nodes_h))
f = np.zeros((nodes_h,1))
x = np.linspace(a,b,nodes_h+2)[1:-1]
h = (b-a)/(nodes_h+1)

for i in range(0,nodes_h):
    for j in range(0,nodes_h):
        if i == j:  
            k[i,j] = 2
        if i-1 == j:
            k[i,j] = -1
        if i+1 == j:
            k[i,j] = -1 
   
for i in range(0,nodes_h):
    f[i,0] = math.sin(2*x[i]) + math.cos(50*x[i])#change function 

        
k = k / (h**2)
#lgs : k * u = f
u = np.linalg.solve(k,f)



plt.plot(x,u,linestyle = "-")
plt.xlabel("x")
plt.ylabel("u(x)")
plt.title("1D Poisson: -u'' = sin(2x) + cos(50x)")
plt.savefig(FIGURES / "poisson_1d.png", dpi=150, bbox_inches="tight")
plt.show()
