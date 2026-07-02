"""Complementary filter state estimator."""

import numpy as np

class Estimator:
  def __init__(self, alpha: float = 0.98) -> None:
    self.alpha = alpha
    self.euler = np.zeros(3)
    self.omega = np.zeros(3)

  def update(self, gyro: np.ndarray, accel: np.ndarray, dt: float) -> None:
    accel_norm = np.linalg.norm(accel)
    if accel_norm > 1e-6:
      roll = np.arctan2(accel[1], accel[2])
      pitch = np.arctan2(-accel[0], np.sqrt(accel[1] ** 2 + accel[2] ** 2))
      accel_euler = np.array([roll, pitch, 0.0])
      self.euler = self.alpha * (self.euler + gyro * dt) + (1.0 - self.alpha) * accel_euler
    else:
      self.euler += gyro * dt
    self.omega = gyro.copy()

  @property
  def attitude(self) -> np.ndarray:
    return self.euler.copy()
