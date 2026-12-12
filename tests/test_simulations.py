import numpy as np
import pytest
from physicslab.simulations import projectile_motion, harmonic_oscillator


def test_projectile_returns_to_ground_and_expected_range():
    t, x, y = projectile_motion(10, 45)
    assert t[-1] == pytest.approx(2 * 10 * np.sin(np.pi / 4) / 9.81)
    assert y[0] == pytest.approx(0)
    assert y[-1] == pytest.approx(0)
    assert x[-1] == pytest.approx(10**2 * np.sin(np.pi / 2) / 9.81)


def test_projectile_rejects_invalid_speed():
    with pytest.raises(ValueError):
        projectile_motion(0, 45)


def test_oscillator_energy_is_approximately_conserved():
    result = harmonic_oscillator(duration=5)
    assert np.ptp(result["total_energy"]) < 1e-7


def test_oscillator_angular_frequency():
    result = harmonic_oscillator(mass=2, spring_constant=8)
    assert result["angular_frequency"] == pytest.approx(2)
