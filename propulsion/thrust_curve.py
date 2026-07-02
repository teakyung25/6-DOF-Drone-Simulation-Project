"""Thrust curve mapping from motor speed to thrust."""

import numpy as np

from config.drone_params import DroneParams


def rpm_to_thrust(rpm: np.ndarray, params: DroneParams) -> np.ndarray:
  omega = rpm * (2.0 * np.pi / 60.0)
  return params.thrust_coeff * omega ** 2
