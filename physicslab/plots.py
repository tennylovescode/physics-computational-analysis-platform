"""Plotting helpers. Save figures to a file or display them interactively."""
from pathlib import Path
import matplotlib.pyplot as plt


def plot_projectile(time, x, y, output: str | Path):
    fig, ax = plt.subplots()
    ax.plot(x, y)
    ax.set(title="Projectile trajectory", xlabel="Horizontal distance (m)", ylabel="Height (m)")
    ax.grid(True)
    fig.tight_layout()
    fig.savefig(output, dpi=160)
    plt.close(fig)


def plot_oscillator(result: dict, output: str | Path):
    fig, axes = plt.subplots(2, 1, figsize=(8, 6), sharex=True)
    axes[0].plot(result["time"], result["position"])
    axes[0].set_ylabel("Position (m)")
    axes[0].grid(True)
    axes[1].plot(result["time"], result["kinetic_energy"], label="Kinetic")
    axes[1].plot(result["time"], result["potential_energy"], label="Potential")
    axes[1].plot(result["time"], result["total_energy"], label="Total", linestyle="--")
    axes[1].set(xlabel="Time (s)", ylabel="Energy (J)")
    axes[1].legend()
    axes[1].grid(True)
    fig.tight_layout()
    fig.savefig(output, dpi=160)
    plt.close(fig)


def plot_motion(frame, output: str | Path):
    fig, axes = plt.subplots(3, 1, figsize=(8, 8), sharex=True)
    for ax, column, label in zip(axes,
        ("position_m", "velocity_m_s", "acceleration_m_s2"),
        ("Position (m)", "Velocity (m/s)", "Acceleration (m/s²)")):
        ax.plot(frame["time_s"], frame[column])
        ax.set_ylabel(label)
        ax.grid(True)
    axes[-1].set_xlabel("Time (s)")
    fig.tight_layout()
    fig.savefig(output, dpi=160)
    plt.close(fig)
