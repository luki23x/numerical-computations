from pathlib import Path
import math
import numpy as np
import matplotlib.pyplot as plt 

FIGURES = Path(__file__).resolve().parent.parent / "figures"


def f(t,y): 
    return -math.cos(y)


h = 1e-5
tn = 0
yn = 1
t_end = 100

x = [tn]
y = [yn]
while tn < t_end:
    y_n1 = yn + h * f(tn,yn)
    yn = y_n1
    tn += h 

    x.append(tn)
    y.append(yn)
    

plt.plot(x,y)
plt.xlabel("t")
plt.ylabel("y(t)")
plt.title("Forward Euler: y' = -cos(y), y(0) = 1")
plt.savefig(FIGURES / "forward_euler_first_order_ode.png", dpi=150, bbox_inches="tight")
plt.show()
