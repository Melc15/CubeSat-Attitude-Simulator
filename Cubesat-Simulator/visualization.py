
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation


def quaternion_to_rotation_matrix(q):
    """Convert scalar-first quaternion [q0, q1, q2, q3] to a rotation matrix."""
    q0, q1, q2, q3 = q / np.linalg.norm(q)

    return np.array([
        [1 - 2 * (q2**2 + q3**2), 2 * (q1*q2 - q0*q3),
         2 * (q1*q3 + q0*q2)],
        [2 * (q1*q2 + q0*q3), 1 - 2 * (q1**2 + q3**2),
         2 * (q2*q3 - q0*q1)],
        [2 * (q1*q3 - q0*q2), 2 * (q2*q3 + q0*q1),
         1 - 2 * (q1**2 + q2**2)]
    ])


def animate_cubesat(time, quaternions):
    """Animate a simple 3D CubeSat body using simulated attitude data."""
    fig = plt.figure(figsize=(9, 8))
    ax = fig.add_subplot(111, projection="3d")

    # CubeSat dimensions in arbitrary visualization units.
    half = 0.5
    vertices = np.array([
        [-half, -half, -half],
        [ half, -half, -half],
        [ half,  half, -half],
        [-half,  half, -half],
        [-half, -half,  half],
        [ half, -half,  half],
        [ half,  half,  half],
        [-half,  half,  half]
    ])

    faces = [
        [0, 1, 2, 3], [4, 5, 6, 7],
        [0, 1, 5, 4], [2, 3, 7, 6],
        [1, 2, 6, 5], [0, 3, 7, 4]
    ]

    # Local coordinate axes, shown as arrows on the CubeSat.
    body_axes = np.eye(3) * 0.9

    def update(frame):
        ax.clear()

        rotation = quaternion_to_rotation_matrix(quaternions[frame])
        rotated_vertices = vertices @ rotation.T

        from mpl_toolkits.mplot3d.art3d import Poly3DCollection

        polygons = [
            rotated_vertices[face] for face in faces
        ]
        cube = Poly3DCollection(
            polygons,
            facecolors="silver",
            edgecolors="black",
            alpha=0.85
        )
        ax.add_collection3d(cube)

        rotated_axes = body_axes @ rotation.T
        origin = np.zeros(3)

        ax.quiver(*origin, *rotated_axes[0], color="red",
                  arrow_length_ratio=0.15)
        ax.quiver(*origin, *rotated_axes[1], color="green",
                  arrow_length_ratio=0.15)
        ax.quiver(*origin, *rotated_axes[2], color="blue",
                  arrow_length_ratio=0.15)

        ax.set_xlim(-1.2, 1.2)
        ax.set_ylim(-1.2, 1.2)
        ax.set_zlim(-1.2, 1.2)
        ax.set_box_aspect((1, 1, 1))
        ax.set_xlabel("X")
        ax.set_ylabel("Y")
        ax.set_zlabel("Z")
        ax.set_title(f"CubeSat Attitude, Simulation Time: {time[frame]:.2f} s")

        return cube,

    animation = FuncAnimation(
        fig, update, frames=len(time),
        interval=30, blit=False, repeat=True
    )

    fig.subplots_adjust(top=0.88, bottom=0.08)
    plt.show()

    return animation
