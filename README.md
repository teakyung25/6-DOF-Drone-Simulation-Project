# Drone 6DOF Simulator

A modular 6-degree-of-freedom quadrotor simulation with rigid-body dynamics, motor/propulsion models, sensor emulation, PID control, and HITL interfaces.

## Project Structure

```
drone_6dof_sim/
├── config/          Simulation, drone, and sensor parameters
├── dynamics/        Rigid-body kinematics and integration
├── propulsion/      Motor models and control mixing
├── sensors/         IMU with noise and bias models
├── control/         Attitude/rate PID and state estimation
├── plant/           Quadrotor plant model and state container
├── simulation/      Simulator loop and timestep management
├── interface/       Serial/UDP HITL communication
├── utils/           Math, rotations, logging helpers
├── visualization/   Trajectory plots and 3D animation
└── tests/           Unit tests
```

## Setup

```bash
uv sync --extra dev
```

## Run

```bash
uv run python main.py
```

## Configuration

Edit `config/sim_config.py`, `config/drone_params.py`, and `config/sensor_config.py` to tune simulation parameters.

## Tests

```bash
uv run pytest
```
