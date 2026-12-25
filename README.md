# Numerical Computations

Finite-difference and time-stepping solvers for ordinary and partial
differential equations, written in Python with NumPy and Matplotlib.

| Problem | Method | Script |
| --- | --- | --- |
| First-order ODE | Forward Euler | [`ode/forward_euler_first_order_ode.py`](ode/forward_euler_first_order_ode.py) |
| Harmonic oscillator | Forward Euler on a first-order system | [`ode/forward_euler_oscillator.py`](ode/forward_euler_oscillator.py) |
| 1D Poisson equation | Central differences, direct solve | [`pde/poisson_1d.py`](pde/poisson_1d.py) |
| 2D Poisson equation | Five-point stencil, Gauss-Seidel iteration | [`pde/poisson_2d.py`](pde/poisson_2d.py) |
| 2D Laplace equation | Five-point stencil, Jacobi iteration | [`pde/laplace_2d.py`](pde/laplace_2d.py) |
| 2D heat equation | Forward Euler in time, central differences in space | [`pde/heat_2d.py`](pde/heat_2d.py) |
| 2D heat equation with a source | Forward Euler in time, central differences in space | [`pde/heat_2d_source.py`](pde/heat_2d_source.py) |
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


### 2D Poisson equation

Solves `Δu = f` on the unit square with `u = 0` on all four sides. The source `f`
is a Gaussian of width `σ = 0.1` in the middle. Uses 10,000 Gauss-Seidel
iterations on a 100 × 100 grid, which take a bit under a minute.

![Solution of the 2D Poisson equation](figures/poisson_2d.png)

The same solution as a heatmap:

![Heatmap of the 2D Poisson solution](figures/poisson_2d_heatmap.png)

### 2D Laplace equation

Solves `Δu = 0` on the unit square with `u(x, 1) = sin(2πx)`, `u(1, y) = sin(πy)`
and zero on the other two sides, using 20,000 Jacobi iterations on a 101 × 101
grid.

![Solution of the 2D Laplace equation](figures/laplace_2d.png)

The same solution as a heatmap:

![Heatmap of the 2D Laplace solution](figures/laplace_2d_heatmap.png)

### 2D heat equation

Solves `u_t = α(u_xx + u_yy)` on the unit square with `α = 1`, on a 100 × 100
grid up to `t = 0.05`. The plate starts with a Gaussian hot spot of width
`σ = 0.1` in the middle. The side `y = 1` is held at `0.5 sin(πx)` and the other
three at zero.

![Animation of the 2D heat equation](figures/heat_2d.gif)

The hot spot flattens out quickly, while heat keeps flowing in from the warm
side. Over time the starting shape is forgotten and the solution approaches the
steady state `0.5 sin(πx) sinh(πy) / sinh(π)`, which solves the Laplace equation.

Forward Euler is only stable here if `dt ≤ 1 / (2α(1/dx² + 1/dy²))`. The script
uses 80% of that limit, which takes about 2,450 steps. Halving the grid spacing
would need four times as many.

### 2D heat equation with a source

Solves `u_t = α(u_xx + u_yy) + f` on a 10 × 10 plate that starts at zero, with
all four sides held at zero. The source `f` is a Gaussian heater at `(4, 4)` and
an equally strong cooler at `(6, 6)`, both on the whole time.

![Animation of the 2D heat equation with a source](figures/heat_2d_source.gif)

The same run as a heatmap, seen from above:

![Heatmap of the 2D heat equation with a source](figures/heat_2d_source_heatmap.gif)

The plate settles once the heat flowing away balances the source. About
two thirds of the heat crosses to the cooler's half; the rest leaves through the
sides.

The update uses NumPy slicing instead of loops over the grid, which makes each
step roughly 200 times faster (shoutout claude).

### 1D wave equation

A string that starts flat and at rest. The left end is shaken with
`3 cos(2πt) e^(-t)` and the right end is held still, so the waves travel
across, flip and come back.

![Animation of the string](figures/wave_1d.gif)

The same run as a heatmap, with time going up:

![Heatmap of the wave over space and time](figures/wave_1d_heatmap.png)

#### Numerical dispersion

An interesting phenomenon of numerical solvers, i stumbled upon while playing with the parameters: a smaller time step can make
the approximation worse. The oscillations come from the solver. This phenomenon is known as numerical dispersion. 

![The same wave with two different time steps](figures/wave_1d_dispersion.png)

## Usage

```bash
git clone https://github.com/luki23x/numerical-computations.git
cd numerical-computations
pip install -r requirements.txt
python ode/forward_euler_oscillator.py
```

Each script shows its plots and saves them to `figures/`.
