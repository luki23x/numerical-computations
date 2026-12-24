import math
import numpy as np
import matplotlib.pyplot as plt 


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
plt.show()