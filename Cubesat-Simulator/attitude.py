
import numpy as np


def quaternion_derivative(quaternion, angular_velocity):
    """
    Calculate the time derivative of a spacecraft attitude quaternion.

    Parameters
    ----------
    quaternion : array, shape (4,)
        Spacecraft attitude quaternion [q0, q1, q2, q3],
        using scalar-first convention.
    angular_velocity : array, shape (3,)
        Body angular velocity [wx, wy, wz] in rad/s.

    Returns
    -------
    array, shape (4,)
        Quaternion time derivative.
    """
    q0, q1, q2, q3 = quaternion
    wx, wy, wz = angular_velocity

    derivative = 0.5 * np.array([
        -q1 * wx - q2 * wy - q3 * wz,
         q0 * wx + q2 * wz - q3 * wy,
         q0 * wy + q3 * wx - q1 * wz,
         q0 * wz + q1 * wy - q2 * wx
    ])

    return derivative


def normalize_quaternion(quaternion):
    """
    Normalize a quaternion so its magnitude equals one.
    """
    magnitude = np.linalg.norm(quaternion)

    if magnitude == 0:
        raise ValueError("Quaternion cannot be zero.")

    return quaternion / magnitude
