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

### Tiny differences, big effect

Here the system is solved twice, and the starting `x` differs by only one
millionth. The two curves look identical until about `t = 14`, then go completely
different ways. This is the butterfly effect.

![x over time for two almost identical starting points](../figures/lorenz_sensitivity.png)

Script: [`lorenz_sensitivity.py`](lorenz_sensitivity.py)

### A butterfly that isn't real

With `ρ = 20`, the solver also draws a butterfly, but only if the time step is
too big. With a smaller step, the curve settles down to a single point instead.
So the butterfly on the left comes from the solver, not from the equations.

![Lorenz system with rho = 20 and two different time steps](../figures/lorenz_step_size.png)

Script: [`lorenz_step_size.py`](lorenz_step_size.py)
