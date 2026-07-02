"""Slowly drifting sensor bias."""

import numpy as np


class BiasModel:
  def __init__(self, initial_bias: np.ndarray, walk_std: float, rng: np.random.Generator) -> None:
    self.bias = initial_bias.copy()
    self.walk_std = walk_std
    self.rng = rng

  def update(self, dt: float) -> None:
    self.bias += self.rng.normal(0.0, self.walk_std * np.sqrt(dt), size=self.bias.shape)

  def apply(self, value: np.ndarray) -> np.ndarray:
    return value + self.bias
