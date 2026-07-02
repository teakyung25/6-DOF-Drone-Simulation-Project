"""Plot simulated trajectory."""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


def plot_trajectory(positions: list[np.ndarray], output: Path | None = None) -> None:
  if not positions:
    return
  data = np.array(positions)
  fig, axes = plt.subplots(3, 1, figsize=(8, 6), sharex=True)
  labels = ["x", "y", "z"]
  for i, ax in enumerate(axes):
    ax.plot(data[:, i])
    ax.set_ylabel(labels[i])
    ax.grid(True)
  axes[-1].set_xlabel("sample")
  fig.suptitle("Position Trajectory")
  plt.tight_layout()
  if output:
    fig.savefig(output)
  else:
    plt.show()
