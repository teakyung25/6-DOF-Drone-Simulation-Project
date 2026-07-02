"""Gaussian sensor noise."""

import numpy as np


class NoiseModel:
  def __init__(self, std: float, rng: np.random.Generator) -> None:
    self.std = std
    self.rng = rng

  def apply(self, value: np.ndarray) -> np.ndarray:
    return value + self.rng.normal(0.0, self.std, size=value.shape)
