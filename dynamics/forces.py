"""Force and torque assembly from motor thrusts."""

import numpy as np

from config.drone_params import DroneParams


def motor_thrusts_to_wrench(thrusts: np.ndarray, params: DroneParams) -> tuple[np.ndarray, np.ndarray]:
  """Convert per-motor thrust [N] to body-frame force and torque."""
  l = params.arm_length
  f_z = np.sum(thrusts)
  forces = np.array([0.0, 0.0, f_z])
  torques = np.array([
    l * (thrusts[1] - thrusts[3]),
    l * (thrusts[2] - thrusts[0]),
    params.drag_coeff * (thrusts[0] - thrusts[1] + thrusts[2] - thrusts[3]),
  ])
  return forces, torques
