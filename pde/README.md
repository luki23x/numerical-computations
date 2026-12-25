# Partial differential equations

[Back to overview](../README.md)

## 1D Poisson equation

Script: [`poisson_1d.py`](poisson_1d.py)

Solves `-u''(x) = f(x)` on `(0, 10)` with `u(0) = u(10) = 0` and
`f(x) = sin(2x) + cos(50x)`. Second-order central differences on 1000 interior
nodes give a tridiagonal system, solved with `numpy.linalg.solve`.

![Solution of the 1D Poisson equation](../figures/poisson_1d.png)

## 2D Poisson equation

Script: [`poisson_2d.py`](poisson_2d.py)

Solves `Δu = f` on the unit square with `u = 0` on all four sides. The source `f`
is a Gaussian of width `σ = 0.1` in the middle. Uses 10,000 Gauss-Seidel
iterations on a 100 × 100 grid, which take a bit under a minute.

![Solution of the 2D Poisson equation](../figures/poisson_2d.png)

The same solution as a heatmap:

![Heatmap of the 2D Poisson solution](../figures/poisson_2d_heatmap.png)

## 2D Laplace equation

Script: [`laplace_2d.py`](laplace_2d.py)

Solves `Δu = 0` on the unit square with `u(x, 1) = sin(2πx)`, `u(1, y) = sin(πy)`
and zero on the other two sides, using 20,000 Jacobi iterations on a 101 × 101
grid.

![Solution of the 2D Laplace equation](../figures/laplace_2d.png)

The same solution as a heatmap:

![Heatmap of the 2D Laplace solution](../figures/laplace_2d_heatmap.png)

## 2D Laplace equation on a disk

Script: [`laplace_2d_disk.py`](laplace_2d_disk.py)

Solves `Δu = 0` on a disk of radius `R = 0.4` centred in the unit square. The
boundary value is a Gaussian in the angle, `g(θ) = exp(-(θ - π/2)² / (2σ²))` with
`σ = 0.4`, so it peaks at the top of the circle. Uses 100,000 Jacobi iterations on
a 601 × 601 grid, which take a minute or two.

![Solution of the 2D Laplace equation on a disk](../figures/laplace_2d_disk.png)

The same solution as a heatmap:

![Heatmap of the 2D Laplace solution on a disk](../figures/laplace_2d_disk_heatmap.png)

The grid stays square: a mask marks the points inside the disk, and all points
outside are reset to `g(θ)` after every iteration. The value at the centre is the
average of the boundary values, about `σ / √(2π) ≈ 0.16`. Starting the iteration
from that value instead of zero makes it converge much faster.

## 2D heat equation

Script: [`heat_2d.py`](heat_2d.py)

Solves `u_t = α(u_xx + u_yy)` on the unit square with `α = 1`, on a 100 × 100
grid up to `t = 0.05`. The plate starts with a Gaussian hot spot of width
`σ = 0.1` in the middle. The side `y = 1` is held at `0.5 sin(πx)` and the other
three at zero.

![Animation of the 2D heat equation](../figures/heat_2d.gif)

The hot spot flattens out quickly, while heat keeps flowing in from the warm
side. Over time the starting shape is forgotten and the solution approaches the
steady state `0.5 sin(πx) sinh(πy) / sinh(π)`, which solves the Laplace equation.

Forward Euler is only stable here if `dt ≤ 1 / (2α(1/dx² + 1/dy²))`. The script
uses 80% of that limit, which takes about 2,450 steps. Halving the grid spacing
would need four times as many.

## 2D heat equation with a source

Script: [`heat_2d_source.py`](heat_2d_source.py)

Solves `u_t = α(u_xx + u_yy) + f` on a 10 × 10 plate that starts at zero, with
all four sides held at zero. The source `f` is a Gaussian heater at `(4, 4)` and
an equally strong cooler at `(6, 6)`, both on the whole time.

![Animation of the 2D heat equation with a source](../figures/heat_2d_source.gif)

The same run as a heatmap, seen from above:

![Heatmap of the 2D heat equation with a source](../figures/heat_2d_source_heatmap.gif)

The plate settles once the heat flowing away balances the source. About
two thirds of the heat crosses to the cooler's half; the rest leaves through the
sides.

The update uses NumPy slicing instead of loops over the grid, which makes each
step roughly 200 times faster (shoutout claude).

## 1D wave equation

Script: [`wave_1d.py`](wave_1d.py)

A string that starts flat and at rest. The left end is shaken with
`3 cos(2πt) e^(-t)` and the right end is held still, so the waves travel
across, flip and come back.

![Animation of the string](../figures/wave_1d.gif)

The same run as a heatmap, with time going up:

![Heatmap of the wave over space and time](../figures/wave_1d_heatmap.png)

### Numerical dispersion

An interesting phenomenon of numerical solvers, i stumbled upon while playing with the parameters: a smaller time step can make
the approximation worse. The oscillations come from the solver. This phenomenon is known as numerical dispersion. 

![The same wave with two different time steps](../figures/wave_1d_dispersion.png)
