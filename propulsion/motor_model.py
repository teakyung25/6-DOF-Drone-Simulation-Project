"""First-order motor dynamics."""

import numpy as np

from config.drone_params import DroneParams
from propulsion.thrust_curve import rpm_to_thrust


class MotorModel:
  def __init__(self, params: DroneParams, num_motors: int = 4) -> None:
    self.params = params
    self.num_motors = num_motors
    self.rpm = np.zeros(num_motors)

  def update(self, commanded_rpm: np.ndarray, dt: float) -> np.ndarray:
    tau = self.params.motor_time_constant
    alpha = dt / (tau + dt)
    self.rpm = (1.0 - alpha) * self.rpm + alpha * np.clip(
      commanded_rpm, 0.0, self.params.max_motor_rpm
    )
    return rpm_to_thrust(self.rpm, self.params)
