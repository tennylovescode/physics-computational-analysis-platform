# Physics Computational Analysis Platform

A small, documented Python project for simulating classical mechanics and analysing experimental motion data. It is designed as a learning and portfolio project: the numerical methods are visible, inputs are validated, and the outputs can be reproduced.

## Features

- **Projectile motion:** ideal two-dimensional trajectory with configurable launch speed, angle and initial height (air resistance neglected).
- **Simple harmonic motion:** numerical solution of the undamped mass-spring equation using SciPy's `solve_ivp` (RK45), including kinetic, potential and total energy.
- **Experimental motion analysis:** read measured time/position values from CSV, estimate velocity and acceleration using numerical gradients, and export a results CSV and plots.
- **Automated tests:** core physics calculations are covered by pytest.

## Setup

Python 3.9 or newer is recommended.

```bash
git clone https://github.com/tennylovescode/physics-computational-analysis-platform.git
cd physics-computational-analysis-platform
python -m venv .venv
# macOS / Linux
source .venv/bin/activate
# Windows PowerShell: .venv\\Scripts\\Activate.ps1
python -m pip install -e ".[dev]"
```

## Run examples

```bash
# Projectile launched at 20 m/s and 45 degrees
physicslab projectile --speed 20 --angle 45

# Mass-spring oscillator
physicslab oscillator --mass 1 --spring 4 --amplitude 1 --duration 10

# Analyse the included sample dataset
physicslab analyse data/sample_motion.csv
```

Each command saves a PNG plot in the current directory. The `analyse` command also saves a processed CSV. Use `--output` to choose a different plot filename; `analyse` additionally accepts `--csv-output`.

## CSV format

The input CSV must contain two numeric columns:

| Column | Meaning | Unit |
|---|---|---|
| `time_s` | Measurement time | seconds |
| `position_m` | Measured position | metres |

At least three rows are required, and time values must be finite and strictly increasing. The analysis uses `numpy.gradient`, so derivatives are estimates and can be sensitive to measurement noise.

## Physics and numerical methods

For projectile motion, the model uses

\\[x(t)=v_0\\cos(\\theta)t,\\qquad y(t)=y_0+v_0\\sin(\\theta)t-\\tfrac12gt^2.\\]

The oscillator solves

\\[m\\ddot{x}+kx=0,\\qquad \\omega=\\sqrt{k/m}.\\]

The ODE is integrated with adaptive Runge-Kutta (RK45). Energy plots help assess numerical conservation. These models are idealisations: projectile drag and damping/friction are not included.

## Tests

```bash
pytest
```

## Project structure

```text
physics-computational-analysis-platform/
├── data/sample_motion.csv
├── physicslab/
│   ├── analysis.py
│   ├── cli.py
│   ├── plots.py
│   └── simulations.py
├── tests/test_simulations.py
├── pyproject.toml
└── README.md
```

## Future improvements

- Add air resistance and compare numerical trajectories with the ideal model.
- Add damped and driven oscillators.
- Include uncertainty propagation and fitting of experimental measurements.
- Add notebooks explaining derivations and comparing analytical and numerical solutions.

## Author

Created by **Tiyiso Thuketana** as a computational physics and scientific Python portfolio project.

## License

MIT. See [LICENSE](LICENSE).
