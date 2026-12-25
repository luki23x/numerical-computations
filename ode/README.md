# Ordinary differential equations

[Back to overview](../README.md)

## Harmonic oscillator

Script: [`forward_euler_oscillator.py`](forward_euler_oscillator.py)

Solves `x'' = -x` with `x(0) = 1`, `x'(0) = 2` by rewriting it as two
first-order equations, then compares the result with the exact solution
`x(t) = cos(t) + 2 sin(t)`.

![Forward Euler solution of the harmonic oscillator](../figures/forward_euler_oscillator.png)

The exact solution stays bounded, but the numerical one does not. Each forward
Euler step multiplies the amplitude by `sqrt(1 + h²)`, so with `h = 0.01` it
has grown by a factor of about 2.7 at `t = 200`. A smaller step slows the
growth but never removes it.

![Error of forward Euler over time](../figures/forward_euler_oscillator_error.png)

## First-order ODE

Script: [`forward_euler_first_order_ode.py`](forward_euler_first_order_ode.py)

Solves `y' = -cos(y)` with `y(0) = 1`. The solution settles at the stable
equilibrium `y = -π/2`.

![Forward Euler solution of a first-order ODE](../figures/forward_euler_first_order_ode.png)

## Lorenz attractor

Script: [`lorenz.py`](lorenz.py)

Solves the Lorenz system

```
x' = σ(y - x)
y' = x(ρ - z) - y
z' = xy - βz
```

with `σ = 10`, `ρ = 28`, `β = 8/3`, starting at `(1, 1, 1)`. Uses forward Euler
with `dt = 0.01` up to `t = 50`.

![Animation of the Lorenz attractor](../figures/lorenz.gif)

The trajectory circles one side then switches to the other, never repeating, 
as the system is inherently chaotic. Due to its chaotic nature the systems outcome
varies drastically, even when only changing the starting parameters ever so slightly.


Here the system is solved twice, once for x = 1 and once for x =1.000001.
The two curves look identical until about `t = 14`, and then start to take completely 
different trajectories. This phenomenon is most commonly referred to as the butterfly effect. 

![x over time for two almost identical starting points](../figures/lorenz_sensitivity.png)

Script: [`lorenz_sensitivity.py`](lorenz_sensitivity.py)



Sc
