
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

from simulation import simulate_rotation
from visualization import animate_cubesat


def main():
    inertia = np.diag([0.02, 0.02, 0.03])
    initial_omega = np.array([0.1, 0.05, 0.02])

    time, omega, quaternions, wheel_speeds = simulate_rotation(
        inertia,
        initial_omega,
        duration=20.0,
        time_step=0.05
    )

    print("CubeSat reaction-wheel simulation complete.")
    print(f"Simulated duration: {time[-1]:.1f} seconds")
    print(f"Time samples: {len(time)}")
    print(f"Final angular velocity: {omega[-1]} rad/s")
    print(f"Final wheel speeds: {wheel_speeds[-1]} rad/s")
    print(f"Final attitude quaternion: {quaternions[-1]}")
    print(
        "Final quaternion magnitude:",
        f"{np.linalg.norm(quaternions[-1]):.6f}"
    )

    # Create the three telemetry graphs.
    fig, axes = plt.subplots(3, 1, figsize=(10, 10))
    fig.suptitle("CubeSat Live Telemetry", fontsize=15)

    labels = ["X-axis", "Y-axis", "Z-axis"]
    omega_lines = []
    wheel_lines = []
    quaternion_lines = []

    for i, label in enumerate(labels):
        line, = axes[0].plot([], [], label=label)
        omega_lines.append(line)

        line, = axes[1].plot([], [], label=f"{label} wheel")
        wheel_lines.append(line)

    for i, label in enumerate(["q0", "q1", "q2", "q3"]):
        line, = axes[2].plot([], [], label=label)
        quaternion_lines.append(line)

    axes[0].set_title("Angular Velocity")
    axes[0].set_ylabel("Body rate (rad/s)")

    axes[1].set_title("Reaction Wheel Speeds")
    axes[1].set_ylabel("Wheel speed (rad/s)")

    axes[2].set_title("Attitude Quaternion")
    axes[2].set_ylabel("Quaternion component")
    axes[2].set_xlabel("Simulation time (s)")

    for ax in axes:
        ax.set_xlim(time[0], time[-1])
        ax.grid(True)
        ax.legend()

    axes[0].set_ylim(np.min(omega) * 1.1, np.max(omega) * 1.1)
    axes[1].set_ylim(np.min(wheel_speeds) * 1.1,
                     np.max(wheel_speeds) * 1.1)
    axes[2].set_ylim(-1.1, 1.1)

    time_marker_lines = [
        ax.axvline(time[0], linestyle="--", alpha=0.6)
        for ax in axes
    ]

    time_label = fig.text(0.5, 0.01, "", ha="center")

    def update(frame):
        current_time = time[:frame + 1]

        for i, line in enumerate(omega_lines):
            line.set_data(current_time, omega[:frame + 1, i])

        for i, line in enumerate(wheel_lines):
            line.set_data(current_time, wheel_speeds[:frame + 1, i])

        for i, line in enumerate(quaternion_lines):
            line.set_data(current_time, quaternions[:frame + 1, i])

        for marker in time_marker_lines:
            marker.set_xdata([time[frame], time[frame]])

        time_label.set_text(
            f"Simulation time: {time[frame]:.2f} seconds"
        )

        return (
            omega_lines
            + wheel_lines
            + quaternion_lines
            + time_marker_lines
            + [time_label]
        )

    animation = FuncAnimation(
        fig,
        update,
        frames=len(time),
        interval=50,
        blit=False,
        repeat=False
    )

    # Keep a reference to the animation while the window is open.
    fig._telemetry_animation = animation

    plt.tight_layout(rect=[0, 0.04, 1, 0.96])
    plt.show()

    # Launch the existing 3D animation after closing telemetry.
    animate_cubesat(time, quaternions)


if __name__ == "__main__":
    main()
