
# CubeSat Attitude Dynamics & Reaction-Wheel Simulator

A Python-based simulation of CubeSat rotational dynamics, quaternion-based attitude propagation, and reaction-wheel behavior. Features numerical integration, animated telemetry plots, and 3D spacecraft orientation visualization.

## Features

- **Rigid-Body Dynamics:** Models spacecraft rotational motion using moment of inertia, applied torque, angular velocity, and gyroscopic coupling.
- **Quaternion Attitude Propagation:** Represents spacecraft orientation using quaternions and maintains unit quaternion normalization.
- **Reaction-Wheel Modeling:** Calculates wheel angular acceleration from motor torque and wheel inertia, with opposing reaction torque applied to the spacecraft.
- **Numerical Integration:** Simulates spacecraft motion over 20 seconds using 401 time samples and SciPy's ODE integration tools.
- **Animated Telemetry:** Visualizes three-axis angular velocity, reaction-wheel speeds, and quaternion components over time.
- **3D Spacecraft Visualization:** Animates CubeSat orientation throughout the simulation.


## Project Structure

- `main.py` — Simulation execution and telemetry visualization
- `simulation.py` — Numerical integration of spacecraft and reaction-wheel states
- `dynamics.py` — Rigid-body rotational dynamics
- `attitude.py` — Quaternion kinematics and normalization
- `reaction_wheels.py` — Reaction-wheel acceleration and reaction torque calculations
- `visualization.py` — 3D CubeSat animation


## Engineering Scope

This project explores spacecraft rotational dynamics, quaternion-based attitude representation, reaction-wheel behavior, numerical integration, and engineering data visualization.

The current implementation is a simplified simulation intended for educational and portfolio purposes. It has not been validated against flight hardware and does not yet implement closed-loop attitude stabilization.

## Future Development

- Closed-loop attitude stabilization and target-orientation tracking
- Reaction-wheel saturation and operating limits
- Simulated gyroscope noise and measurement errors
- Quantitative attitude-control performance analysis
- Automated tests and model validation
