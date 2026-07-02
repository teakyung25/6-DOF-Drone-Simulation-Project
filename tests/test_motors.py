"""Motor and mixer unit tests."""

import numpy as np

from config.drone_params import DroneParams
from propulsion.mixer import mix_controls
from propulsion.motor_model import MotorModel
from propulsion.thrust_curve import rpm_to_thrust


def test_rpm_to_thrust_zero():
  params = DroneParams()
  assert np.allclose(rpm_to_thrust(np.zeros(4), params), 0.0)


def test_mixer_hover_symmetry():
  params = DroneParams()
  rpm = mix_controls(0.5, 0.0, 0.0, 0.0, params)
  assert np.allclose(rpm, np.full(4, 0.5 * params.max_motor_rpm))


def test_motor_model_first_order_response():
  params = DroneParams(motor_time_constant=0.1)
  motors = MotorModel(params)
  thrust = motors.update(np.full(4, params.max_motor_rpm), 0.1)
  assert np.all(thrust > 0.0)
