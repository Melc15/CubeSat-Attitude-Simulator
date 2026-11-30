
import numpy as np
from scipy.integrate import solve_ivp

from dynamics import angular_acceleration
from attitude import quaternion_derivative, normalize_quaternion
from reaction_wheels import calculate_wheel_acceleration


def simulate_rotation(
    inertia,
    initial_angular_velocity,
    duration=20.0,
    time_step=0.05,
    wheel_inertia=0.0001,
    motor_torque=np.array([0.001, 0.001, 0.001])
):
    """
    Simulate CubeSat attitude dynamics with three reaction wheels.

    State:
        Quaternion: [q0, q1, q2, q3]
        Body angular velocity: [wx, wy, wz]
        Wheel speeds: [wx_wheel, wy_wheel, wz_wheel]

    Motor torques are positive when accelerating the wheels
    in their respective positive body-axis directions.
    """

    motor_torque = np.asarray(motor_torque, dtype=float)
    wheel_inertia = np.asarray(wheel_inertia, dtype=float)

    if wheel_inertia.ndim == 0:
        wheel_inertia = np.full(3, wheel_inertia)

    if wheel_inertia.shape != (3,) or np.any(wheel_inertia <= 0):
        raise ValueError("Wheel inertia must be positive, scalar or length 3.")

    if motor_torque.shape != (3,):
        raise ValueError("Motor torque must contain three values.")

    initial_quaternion = np.array([1.0, 0.0, 0.0, 0.0])
    initial_wheel_speeds = np.zeros(3)

    initial_state = np.concatenate((
        initial_quaternion,
        initial_angular_velocity,
        initial_wheel_speeds
    ))

    def equations_of_motion(t, state):
        quaternion = state[:4]
        angular_velocity = state[4:7]
        wheel_speeds = state[7:10]

        q_dot = quaternion_derivative(
            quaternion, angular_velocity
        )

        # Wheel momentum is measured relative to the spacecraft body.
        wheel_momentum = wheel_inertia * wheel_speeds

        # Total body-frame angular momentum includes wheel momentum.
        total_momentum = (
            inertia @ angular_velocity + wheel_momentum
        )

        # Motor torques act oppositely on the spacecraft body.
        body_torque = -motor_torque

        omega_dot = np.linalg.solve(
            inertia,
            body_torque
            - np.cross(angular_velocity, total_momentum)
        )

        wheel_acceleration = calculate_wheel_acceleration(
            motor_torque, wheel_inertia
        )

        return np.concatenate((
            q_dot,
            omega_dot,
            wheel_acceleration
        ))

    time = np.arange(
        0.0, duration + time_step / 2, time_step
    )

    solution = solve_ivp(
        equations_of_motion,
        (0.0, duration),
        initial_state,
        t_eval=time,
        rtol=1e-8,
        atol=1e-10
    )

    if not solution.success:
        raise RuntimeError(solution.message)

    states = solution.y.T

    quaternions = np.array([
        normalize_quaternion(state[:4])
        for state in states
    ])

    angular_velocities = states[:, 4:7]
    wheel_speeds = states[:, 7:10]

    return time, angular_velocities, quaternions, wheel_speeds
