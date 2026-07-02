"""Control allocation: roll/pitch/yaw/throttle to per-motor commands."""

import numpy as np

from config.drone_params import DroneParams


def mix_controls(
  throttle: float,
  roll: float,
  pitch: float,
  yaw: float,
  params: DroneParams,
) -> np.ndarray:
  """Return commanded RPM for motors [FR, BR, BL, FL] in X configuration."""
  base = throttle * params.max_motor_rpm
  scale = 0.25 * params.max_motor_rpm
  return np.array([
    base - pitch * scale - roll * scale - yaw * scale,
    base - pitch * scale + roll * scale + yaw * scale,
    base + pitch * scale + roll * scale - yaw * scale,
    base + pitch * scale - roll * scale + yaw * scale,
  ])
