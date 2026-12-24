# Numerical Computations

Finite-difference and time-stepping solvers for ordinary and partial
differential equations, written in Python with NumPy and Matplotlib.

| Problem | Method | Script |
| --- | --- | --- |
| First-order ODE | Forward Euler | [`ode/forward_euler_first_order_ode.py`](ode/forward_euler_first_order_ode.py) |
| Harmonic oscillator | Forward Euler on a first-order system | [`ode/forward_euler_oscillator.py`](ode/forward_euler_oscillator.py) |
| 1D Poisson equation | Central differences, direct solve | [`pde/poisson_1d.py`](pde/poisson_1d.py) |
| 2D Laplace equation | Five-point stencil, Jacobi iteration | [`pde/laplace_2d.py`](pde/laplace_2d.py) |
| 1D wave equation | Central differences in space and time | [`pde/wave_1d.py`](pde/wave_1d.py) |

## Ordinary differential equations

### Harmonic oscillator

Solves `x'' = -x` with `x(0) = 1`, `x'(0) = 2` by rewriting it as two
first-order equations, then compares the result with the exact solution
`x(t) = cos(t) + 2 sin(t)`.

![Forward Euler solution of the harmonic oscillator](figures/forward_euler_oscillator.png)

The exact solution stays bounded, but the numerical one does not. Each forward
Euler step multiplies the amplitude by `sqrt(1 + h²)`, so with `h = 0.01` it
has grown by a factor of about 2.7 at `t = 200`. A smaller step slows the
growth but never removes it.

![Error of forward Euler over time](figures/forward_euler_oscillator_error.png)

### First-order ODE

Solves `y' = -cos(y)` with `y(0) = 1`. The solution settles at the stable
equilibrium `y = -π/2`.

![Forward Euler solution of a first-order ODE](figures/forward_euler_first_order_ode.png)

## Partial differential equations

### 1D Poisson equation

Solves `-u''(x) = f(x)` on `(0, 10)` with `u(0) = u(10) = 0` and
`f(x) = sin(2x) + cos(50x)`. Second-order central differences on 1000 interior
nodes give a tridiagonal system, solved with `numpy.linalg.solve`.

![Solution of the 1D Poisson equation](figures/poisson_1d.png)

The `cos(50x)` term is barely visible in the solution: inverting the second
derivative divides a term of frequency `k` by `k²`, here 2500.

### 2D Laplace equation

Solves `Δu = 0` on the unit square with `u(x, 0) = 2 sin(x) - sin(2x)` and
zero on the other three sides, using 20,000 Jacobi iterations on a 101 × 101
grid.

![Solution of the 2D Laplace equation](figures/laplace_2d.png)

The boundary values do not match at the corner `(1, 0)`, which causes the sharp
drop there.

### 1D wave equation

A string that starts flat and at rest. The left end is shaken with
`3 cos(2πt) e^(-t)` and the right end is held still, so the waves travel
across, flip and come back.

![Animation of the string](figures/wave_1d.gif)

The same run as a heatmap, with time going up:

![Heatmap of the wave over space and time](figures/wave_1d_heatmap.png)

#### An interesting phenomenon of numerical solvers: numerical dispersion

You would expect a smaller time step to give a better result. Here it does the
opposite:

![The same wave with two different time steps](figures/wave_1d_dispersion.png)

The left end starts with a sudden jump, and a jump is made up of waves of all
lengths. When `c dt/dx = 1`, they all travel at the right speed and the jump
stays sharp. With a smaller time step the short waves travel too slowly, fall
behind and show up as wiggles. The real string doesn't do this, it comes purely
from the numerical method.

Script: [`pde/wave_1d_dispersion.py`](pde/wave_1d_dispersion.py)

## Usage

```bash
git clone https://github.com/luki23x/numerical-computations.git
cd numerical-computations
pip install -r requirements.txt
python ode/forward_euler_oscillator.py
```

Each script shows its plots and saves them to `figures/`.
