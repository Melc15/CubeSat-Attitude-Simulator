"""
    1. Calculate reaction-wheel angular acceleration.

    Parameters:
        motor_torque : float or array
            Motor torque in N*m.
        wheel_inertia : float or array
            Wheel rotational inertia in kg*m^2.

    Returns: Wheel angular acceleration in rad/s^2.

    2. Calculate the torque applied to the spacecraft body by its reaction-wheel motors.

    Parameters:
    motor_torque : float or array
        Motor torque applied to the wheels in N*m.

    Returns: Reaction torque applied to the spacecraft in N*m.

 """


import numpy as np


def calculate_wheel_acceleration(motor_torque, wheel_inertia):

    if np.any(np.asarray(wheel_inertia) <= 0):
        raise ValueError("Wheel inertia must be positive.")

    return np.asarray(motor_torque) / np.asarray(wheel_inertia)


def calculate_body_reaction_torque(motor_torque):
    return -np.asarray(motor_torque)
