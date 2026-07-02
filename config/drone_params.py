"""Physical parameters for the quadrotor."""

from dataclasses import dataclass
import numpy as np


@dataclass
class DroneParams:
  mass: float = 1.0
  arm_length: float = 0.25
  max_motor_rpm: float = 12000.0
  thrust_coeff: float = 1.2e-6
  drag_coeff: float = 0.1
  motor_time_constant: float = 0.02
  inertia: np.ndarray | None = None

  def __post_init__(self) -> None:
    if self.inertia is None:
      self.inertia = np.diag([0.02, 0.02, 0.04])
