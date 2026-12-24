from pathlib import Path
import math
import matplotlib.pyplot as plt
import numpy as np

FIGURES = Path(__file__).resolve().parent.parent / "figures"

def f1(y1,t,y):
    return y1

    
def f2(y1,t,y):
    return -y


#i.c's

y_0 = 1
y_prime0 = 2
t_end = 1000
t = 0
h = 1.e-2

y_n1 = 0
y1_n1 = 0
y1_n = y_prime0
y_n = y_0

t_axis = [t]
y_axis = [y_0]

while t < t_end:
    y1_n1 = y1_n + h*f2(y1_n,t,y_n)
    y_n1 = y_n + h*f1(y1_n,t,y_n)

    y1_n = y1_n1
    y_n = y_n1

    t +=h 

    t_axis.append(t)
    y_axis.append(y_n)



#comparison analytical vs numerical: 

# x'' + kx = 0 ,k >0
# x(t) = c1 * cos(sqrt(k)t) + c2 * sin(sqrt(k)t)
# in this case with the specified i.c.s 
# x(t) = cos(t) + 2*sin(t)

t_arr = np.array(t_axis)
y_analytical = np.cos(t_arr) + 2*np.sin(t_arr)

y_num = np.array(y_axis)

y_error = abs(y_analytical -y_num)

plt.figure()
plt.plot(t_axis,y_analytical, label = 'analytical',color = 'red')
plt.plot(t_axis,y_axis, label = 'forward euler', color = 'blue')
plt.xlabel('t')
plt.ylabel('x(t)')
plt.title("Forward Euler: x'' = -x")
plt.legend()
plt.savefig(FIGURES / "forward_euler_oscillator.png", dpi=150, bbox_inches="tight")

plt.figure()
plt.semilogy(t_axis,y_error)
plt.xlabel('t')
plt.ylabel('absolute error')
plt.title('Forward Euler: error against the exact solution')
plt.savefig(FIGURES / "forward_euler_oscillator_error.png", dpi=150, bbox_inches="tight")


plt.show()
