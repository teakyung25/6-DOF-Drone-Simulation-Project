"""Simulation-wide configuration."""

from dataclasses import dataclass


@dataclass
class SimConfig:
  duration: float = 10.0
  dt: float = 0.001
  control_dt: float = 0.002
  sensor_dt: float = 0.005
  gravity: float = 9.81
  seed: int = 42
  log_interval: float = 0.1
