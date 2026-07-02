"""Simulation event loop helpers."""

from collections.abc import Callable


def run_loop(
  num_steps: int,
  on_physics: Callable[[], None],
  on_control: Callable[[], None] | None = None,
  on_sensor: Callable[[], None] | None = None,
  should_run_control: Callable[[], bool] | None = None,
  should_run_sensor: Callable[[], bool] | None = None,
) -> None:
  for _ in range(num_steps):
    if should_run_sensor and should_run_sensor() and on_sensor:
      on_sensor()
    if should_run_control and should_run_control() and on_control:
      on_control()
    on_physics()
