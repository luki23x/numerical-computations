# Numerical Computations

A collection of numerical methods experiments in Python.

## Contents

### `poisson_1d.py` — 1D Poisson equation solver

Solves the 1D Poisson equation

    -u''(x) = f(x),   x in (a, b),   u(a) = u(b) = 0

with a second-order central finite-difference scheme on a uniform grid of
interior nodes. The resulting tridiagonal linear system `K u = f` is solved
with `numpy.linalg.solve`, and the solution is plotted with matplotlib.

Change the right-hand side `f`, the interval `[a, b]` and the number of
nodes `nodes_h` at the top of the script.

## Usage

```bash
pip install -r requirements.txt
python poisson_1d.py
```
