"""IMU sensor model."""

import numpy as np

from config.sensor_config import SensorConfig
from dynamics import quaternion as quat
from sensors.bias_model import BiasModel
from sensors.noise_model import NoiseModel


class IMU:
  def __init__(self, config: SensorConfig, rng: np.random.Generator) -> None:
    self.config = config
    self.gyro_noise = NoiseModel(config.gyro_noise_std, rng)
    self.accel_noise = NoiseModel(config.accel_noise_std, rng)
    self.gyro_bias = BiasModel(
      rng.normal(0.0, config.gyro_bias_std, 3), config.gyro_bias_walk, rng
    )
    self.accel_bias = BiasModel(
      rng.normal(0.0, config.accel_bias_std, 3), config.accel_bias_walk, rng
    )

  def measure(
    self,
    omega: np.ndarray,
    accel_true: np.ndarray,
    dt: float,
  ) -> tuple[np.ndarray, np.ndarray]:
    self.gyro_bias.update(dt)
    self.accel_bias.update(dt)
    gyro = self.gyro_noise.apply(self.gyro_bias.apply(omega))
    accel = self.accel_noise.apply(self.accel_bias.apply(accel_true))
    return gyro, accel

  @staticmethod
  def true_accel(omega: np.ndarray, v_dot: np.ndarray, q: np.ndarray, gravity: float) -> np.ndarray:
    gravity_body = quat.rotate_vector(
      np.array([1.0, 0.0, 0.0, 0.0]), np.array([0.0, 0.0, -gravity])
    )
    return v_dot - np.cross(omega, v_dot) + gravity_body
