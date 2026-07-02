"""Quadrotor plant model."""

import numpy as np

from config.drone_params import DroneParams
from config.sim_config import SimConfig
from dynamics.forces import motor_thrusts_to_wrench
from dynamics.integrator import rk4_step
from plant.state import State
from propulsion.motor_model import MotorModel


class Quadrotor:
  def __init__(self, sim_config: SimConfig, params: DroneParams | None = None) -> None:
    self.sim_config = sim_config
    self.params = params or DroneParams()
    self.state = State.initial()
    self.motors = MotorModel(self.params)

  def step(self, motor_rpm_cmd: np.ndarray) -> State:
    thrusts = self.motors.update(motor_rpm_cmd, self.sim_config.dt)
    forces, torques = motor_thrusts_to_wrench(thrusts, self.params)
    self.state = rk4_step(
      self.state,
      forces,
      torques,
      self.sim_config.dt,
      self.params.mass,
      self.params.inertia,
      self.sim_config.gravity,
    )
    return self.state
