"""Tools for analysing measured one-dimensional motion data."""
from pathlib import Path
import numpy as np
import pandas as pd


def analyse_motion_csv(path: str | Path) -> pd.DataFrame:
    """Read a CSV with time_s and position_m; add numerical derivatives."""
    frame = pd.read_csv(path)
    required = {"time_s", "position_m"}
    missing = required.difference(frame.columns)
    if missing:
        raise ValueError(f"CSV is missing required columns: {', '.join(sorted(missing))}")
    time = frame["time_s"].to_numpy(dtype=float)
    position = frame["position_m"].to_numpy(dtype=float)
    if len(time) < 3:
        raise ValueError("At least three measurements are required")
    if not np.all(np.isfinite(time)) or not np.all(np.isfinite(position)):
        raise ValueError("time_s and position_m must contain finite numbers")
    if np.any(np.diff(time) <= 0):
        raise ValueError("time_s values must be strictly increasing")
    frame["velocity_m_s"] = np.gradient(position, time)
    frame["acceleration_m_s2"] = np.gradient(frame["velocity_m_s"].to_numpy(), time)
    return frame


def motion_summary(frame: pd.DataFrame) -> dict[str, float]:
    """Summarise duration, displacement and peak speed from analysed data."""
    if not {"time_s", "position_m", "velocity_m_s"}.issubset(frame.columns):
        raise ValueError("Pass a DataFrame returned by analyse_motion_csv")
    return {
        "duration_s": float(frame.time_s.iloc[-1] - frame.time_s.iloc[0]),
        "displacement_m": float(frame.position_m.iloc[-1] - frame.position_m.iloc[0]),
        "mean_velocity_m_s": float((frame.position_m.iloc[-1] - frame.position_m.iloc[0]) /
                                    (frame.time_s.iloc[-1] - frame.time_s.iloc[0])),
        "maximum_speed_m_s": float(frame.velocity_m_s.abs().max()),
    }
