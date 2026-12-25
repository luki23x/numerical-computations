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
