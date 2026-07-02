"""Sensor noise and bias configuration."""

from dataclasses import dataclass


@dataclass
class SensorConfig:
  gyro_noise_std: float = 0.01
  accel_noise_std: float = 0.05
  gyro_bias_std: float = 0.001
  accel_bias_std: float = 0.01
  gyro_bias_walk: float = 1e-5
  accel_bias_walk: float = 1e-4
