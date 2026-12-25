# Numerical Computations

Finite-difference and time-stepping solvers for ordinary and partial
differential equations, written in Python with NumPy and Matplotlib.

![Heatmap of a heated and cooled plate](figures/heat_2d_source_heatmap.gif)

## Solvers

Click a problem for the equations, plots and notes, or browse by topic:
[ordinary](ode/README.md) and [partial](pde/README.md) differential equations.

| Problem | Method | Script |
| --- | --- | --- |
| [First-order ODE](ode/README.md#first-order-ode) | Forward Euler | [`ode/forward_euler_first_order_ode.py`](ode/forward_euler_first_order_ode.py) |
| [Harmonic oscillator](ode/README.md#harmonic-oscillator) | Forward Euler on a first-order system | [`ode/forward_euler_oscillator.py`](ode/forward_euler_oscillator.py) |
| [Lorenz attractor](ode/README.md#lorenz-attractor) | Forward Euler on a first-order system | [`ode/lorenz.py`](ode/lorenz.py) |
| [1D Poisson equation](pde/README.md#1d-poisson-equation) | Central differences, direct solve | [`pde/poisson_1d.py`](pde/poisson_1d.py) |
| [2D Poisson equation](pde/README.md#2d-poisson-equation) | Five-point stencil, Gauss-Seidel iteration | [`pde/poisson_2d.py`](pde/poisson_2d.py) |
| [2D Laplace equation](pde/README.md#2d-laplace-equation) | Five-point stencil, Jacobi iteration | [`pde/laplace_2d.py`](pde/laplace_2d.py) |
| [2D Laplace equation on a disk](pde/README.md#2d-laplace-equation-on-a-disk) | Five-point stencil, Jacobi iteration | [`pde/laplace_2d_disk.py`](pde/laplace_2d_disk.py) |
| [2D heat equation](pde/README.md#2d-heat-equation) | Forward Euler in time, central differences in space | [`pde/heat_2d.py`](pde/heat_2d.py) |
| [2D heat equation with a source](pde/README.md#2d-heat-equation-with-a-source) | Forward Euler in time, central differences in space | [`pde/heat_2d_source.py`](pde/heat_2d_source.py) |
| [1D wave equation](pde/README.md#1d-wave-equation) | Central differences in space and time | [`pde/wave_1d.py`](pde/wave_1d.py) |

## Usage

```bash
git clone https://github.com/luki23x/numerical-computations.git
cd numerical-computations
pip install -r requirements.txt
python ode/forward_euler_oscillator.py
```

Each script shows its plots and saves them to `figures/`.
