"""General math utilities."""

import numpy as np


def clamp(value: float, low: float, high: float) -> float:
  return max(low, min(high, value))


def skew(v: np.ndarray) -> np.ndarray:
  x, y, z = v
  return np.array([
    [0.0, -z, y],
    [z, 0.0, -x],
    [-y, x, 0.0],
  ])
