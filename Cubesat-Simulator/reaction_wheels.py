
import numpy as np


def calculate_wheel_acceleration(motor_torque, wheel_inertia):
    """
    Calculate reaction-wheel angular acceleration.

    Parameters
    ----------
    motor_torque : float or array
        Motor torque in N*m.
    wheel_inertia : float or array
        Wheel rotational inertia in kg*m^2.

    Returns
    -------
    array
        Wheel angular acceleration in rad/s^2.
    """
    if np.any(np.asarray(wheel_inertia) <= 0):
        raise ValueError("Wheel inertia must be positive.")

    return np.asarray(motor_torque) / np.asarray(wheel_inertia)


def calculate_body_reaction_torque(motor_torque):
    """
    Calculate the torque applied to the spacecraft body
    by its reaction-wheel motors.

    Parameters
    ----------
    motor_torque : float or array
        Motor torque applied to the wheels in N*m.

    Returns
    -------
    array
        Reaction torque applied to the spacecraft in N*m.
    """
    return -np.asarray(motor_torque)
