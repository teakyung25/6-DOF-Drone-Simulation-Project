"""Debug dashboard for live simulation metrics."""

import matplotlib.pyplot as plt
import numpy as np


def show_state_history(positions: list[np.ndarray], omegas: list[np.ndarray] | None = None) -> None:
  if not positions:
    return
  pos = np.array(positions)
  fig, ax = plt.subplots(2 if omegas else 1, 1, figsize=(10, 6))
  axes = np.atleast_1d(ax)
  axes[0].plot(pos)
  axes[0].set_title("Position")
  axes[0].legend(["x", "y", "z"])
  axes[0].grid(True)
  if omegas:
    rate = np.array(omegas)
    axes[1].plot(rate)
    axes[1].set_title("Angular Rate")
    axes[1].legend(["p", "q", "r"])
    axes[1].grid(True)
  plt.tight_layout()
  plt.show()
