"""Controller unit tests."""

import numpy as np

from config.sim_config import SimConfig
from control.controller_interface import ControllerInterface
from control.pid_rate import PIDRate


def test_pid_rate_zero_error():
  pid = PIDRate(kp=1.0, ki=0.0, kd=0.0, dt=0.01)
  out = pid.update(np.zeros(3), np.zeros(3))
  assert np.allclose(out, 0.0)


def test_controller_interface_returns_four_commands():
  ctrl = ControllerInterface(SimConfig(control_dt=0.01))
  throttle, roll, pitch, yaw = ctrl.update(np.zeros(3), np.array([0.0, 0.0, 9.81]))
  assert isinstance(throttle, float)
  assert all(isinstance(v, (float, np.floating)) for v in (roll, pitch, yaw))
