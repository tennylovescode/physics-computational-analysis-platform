"""Analytical and numerical mechanics simulations."""
from __future__ import annotations
import numpy as np
from scipy.integrate import solve_ivp


def projectile_motion(speed: float, angle_deg: float, height: float = 0.0,
                      gravity: float = 9.81, points: int = 300):
    """Return time, horizontal position and vertical position arrays.

    Air resistance is neglected. The projectile lands when y returns to zero.
    """
    if speed <= 0 or gravity <= 0 or height < 0 or points < 2:
        raise ValueError("speed/gravity must be positive, height non-negative, points >= 2")
    theta = np.deg2rad(angle_deg)
    vx, vy = speed * np.cos(theta), speed * np.sin(theta)
    discriminant = vy**2 + 2 * gravity * height
    flight_time = (vy + np.sqrt(discriminant)) / gravity
    if flight_time <= 0:
        raise ValueError("These parameters do not produce a forward flight")
    t = np.linspace(0, flight_time, points)
    x = vx * t
    y = height + vy * t - 0.5 * gravity * t**2
    return t, x, y


def harmonic_oscillator(mass: float = 1.0, spring_constant: float = 4.0,
                        amplitude: float = 1.0, initial_velocity: float = 0.0,
                        duration: float = 10.0, points: int = 1000):
    """Numerically solve an ideal undamped mass-spring oscillator."""
    if mass <= 0 or spring_constant <= 0 or duration <= 0 or points < 2:
        raise ValueError("mass, spring_constant and duration must be positive; points >= 2")
    omega = np.sqrt(spring_constant / mass)
    def rhs(_t, state):
        position, velocity = state
        return velocity, -(spring_constant / mass) * position
    t_eval = np.linspace(0, duration, points)
    solution = solve_ivp(rhs, (0, duration), (amplitude, initial_velocity),
                         t_eval=t_eval, method="RK45", rtol=1e-9, atol=1e-11)
    if not solution.success:
        raise RuntimeError(solution.message)
    x, v = solution.y
    kinetic = 0.5 * mass * v**2
    potential = 0.5 * spring_constant * x**2
    return {"time": solution.t, "position": x, "velocity": v,
            "kinetic_energy": kinetic, "potential_energy": potential,
            "total_energy": kinetic + potential, "angular_frequency": omega}
