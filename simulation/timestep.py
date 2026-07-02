"""Timestep scheduling for multi-rate simulation."""

from dataclasses import dataclass


@dataclass
class TimestepScheduler:
  physics_dt: float
  control_dt: float
  sensor_dt: float

  def __post_init__(self) -> None:
    self._control_accum = 0.0
    self._sensor_accum = 0.0

  def step(self) -> tuple[bool, bool]:
    self._control_accum += self.physics_dt
    self._sensor_accum += self.physics_dt
    run_control = False
    run_sensor = False
    if self._control_accum >= self.control_dt - 1e-12:
      self._control_accum = 0.0
      run_control = True
    if self._sensor_accum >= self.sensor_dt - 1e-12:
      self._sensor_accum = 0.0
      run_sensor = True
    return run_control, run_sensor
