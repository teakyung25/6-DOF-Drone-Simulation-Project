"""Main simulation orchestrator."""

import numpy as np

from config.drone_params import DroneParams
from config.sensor_config import SensorConfig
from config.sim_config import SimConfig
from control.controller_interface import ControllerInterface
from plant.quadrotor import Quadrotor
from propulsion.mixer import mix_controls
from sensors.imu import IMU
from simulation.timestep import TimestepScheduler


class Simulator:
  def __init__(self, config: SimConfig) -> None:
    self.config = config
    self.rng = np.random.default_rng(config.seed)
    self.plant = Quadrotor(config, DroneParams())
    self.imu = IMU(SensorConfig(), self.rng)
    self.controller = ControllerInterface(config)
    self.scheduler = TimestepScheduler(config.dt, config.control_dt, config.sensor_dt)
    self.history: list[np.ndarray] = []
    self.motor_cmd = np.zeros(4)

  def run(self) -> list[np.ndarray]:
    steps = int(self.config.duration / self.config.dt)
    for _ in range(steps):
      run_control, run_sensor = self.scheduler.step()
      state = self.plant.state

      if run_sensor:
        accel = np.array([0.0, 0.0, self.config.gravity])
        gyro, accel_meas = self.imu.measure(state.omega, accel, self.config.sensor_dt)
        if run_control:
          throttle, roll, pitch, yaw = self.controller.update(gyro, accel_meas)
          self.motor_cmd = mix_controls(throttle, roll, pitch, yaw, self.plant.params)

      self.plant.step(self.motor_cmd)
      if int(_ * self.config.dt / self.config.log_interval) != int(
        (_ - 1) * self.config.dt / self.config.log_interval
      ):
        self.history.append(state.pos.copy())

    return self.history
