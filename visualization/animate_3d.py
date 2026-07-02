"""3D trajectory animation."""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from mpl_toolkits.mplot3d import Axes3D  # noqa: F401


def animate_trajectory(positions: list[np.ndarray], output: Path | None = None) -> None:
  if not positions:
    return
  data = np.array(positions)
  fig = plt.figure(figsize=(8, 6))
  ax = fig.add_subplot(111, projection="3d")
  ax.plot(data[:, 0], data[:, 1], data[:, 2])
  ax.set_xlabel("x")
  ax.set_ylabel("y")
  ax.set_zlabel("z")
  ax.set_title("3D Trajectory")
  if output:
    fig.savefig(output)
  else:
    plt.show()
