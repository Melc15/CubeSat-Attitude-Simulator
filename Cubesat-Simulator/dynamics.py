
"""
CubeSat rotational dynamics.
"""

import numpy as np


def angular_acceleration(inertia, angular_velocity, torque):
    """
    Calculate angular acceleration using Euler's rigid-body equation.

    Parameters
    ----------
    inertia : 3x3 numpy array (kg*m^2)
    angular_velocity : 3-element array (rad/s)
    torque : 3-element array (N*m)

    Returns
    -------
    Angular acceleration in rad/s^2.
    """
    angular_momentum = inertia @ angular_velocity

    gyroscopic_torque = np.cross(
        angular_velocity,
        angular_momentum
    )

    net_torque = torque - gyroscopic_torque

    return np.linalg.solve(inertia, net_torque)
