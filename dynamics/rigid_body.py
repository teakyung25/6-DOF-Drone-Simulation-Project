"""Rigid-body dynamics for a 6DOF vehicle."""

import numpy as np

from dynamics import quaternion as quat


def translational_acceleration(
  forces_body: np.ndarray,
  mass: float,
  q: np.ndarray,
  gravity: float,
) -> np.ndarray:
  thrust_world = quat.rotate_vector(q, forces_body)
  gravity_vec = np.array([0.0, 0.0, -gravity * mass])
  return (thrust_world + gravity_vec) / mass


def rotational_acceleration(
  torques_body: np.ndarray,
  omega: np.ndarray,
  inertia: np.ndarray,
) -> np.ndarray:
  return np.linalg.solve(inertia, torques_body - np.cross(omega, inertia @ omega))
