"""PID controller for attitude (Euler angles)."""

import numpy as np


class PIDAttitude:
  def __init__(self, kp: float, ki: float, kd: float, dt: float) -> None:
    self.kp = kp
    self.ki = ki
    self.kd = kd
    self.dt = dt
    self.integral = np.zeros(3)
    self.prev_error = np.zeros(3)

  def update(self, setpoint: np.ndarray, measured: np.ndarray) -> np.ndarray:
    error = setpoint - measured
    self.integral += error * self.dt
    derivative = (error - self.prev_error) / self.dt
    self.prev_error = error.copy()
    return self.kp * error + self.ki * self.integral + self.kd * derivative

  def reset(self) -> None:
    self.integral.fill(0.0)
    self.prev_error.fill(0.0)
