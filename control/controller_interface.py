"""High-level flight controller interface."""

import numpy as np

from config.sim_config import SimConfig
from control.estimator import Estimator
from control.pid_attitude import PIDAttitude
from control.pid_rate import PIDRate


class ControllerInterface:
  def __init__(self, config: SimConfig) -> None:
    self.config = config
    self.estimator = Estimator()
    self.attitude_pid = PIDAttitude(kp=4.0, ki=0.0, kd=0.5, dt=config.control_dt)
    self.rate_pid = PIDRate(kp=0.15, ki=0.05, kd=0.003, dt=config.control_dt)
    self.attitude_setpoint = np.zeros(3)
    self.rate_setpoint = np.zeros(3)
    self.throttle = 0.5

  def update(self, gyro: np.ndarray, accel: np.ndarray) -> tuple[float, float, float, float]:
    self.estimator.update(gyro, accel, self.config.control_dt)
    rate_cmd = self.attitude_pid.update(self.attitude_setpoint, self.estimator.attitude)
    torque_cmd = self.rate_pid.update(rate_cmd, gyro)
    return self.throttle, torque_cmd[0], torque_cmd[1], torque_cmd[2]
