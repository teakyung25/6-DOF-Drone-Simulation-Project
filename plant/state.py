"""Simulation state container."""

from dataclasses import dataclass

import numpy as np


@dataclass
class State:
  pos: np.ndarray
  v: np.ndarray
  q: np.ndarray
  omega: np.ndarray

  @classmethod
  def initial(cls) -> "State":
    return cls(
      pos=np.zeros(3),
      v=np.zeros(3),
      q=np.array([1.0, 0.0, 0.0, 0.0]),
      omega=np.zeros(3),
    )

  def as_vector(self) -> np.ndarray:
    return np.concatenate([self.pos, self.v, self.q, self.omega])
