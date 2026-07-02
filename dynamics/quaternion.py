"""Quaternion utilities for attitude representation."""

import numpy as np


def normalize(q: np.ndarray) -> np.ndarray:
  n = np.linalg.norm(q)
  return q / n if n > 1e-12 else np.array([1.0, 0.0, 0.0, 0.0])


def multiply(q1: np.ndarray, q2: np.ndarray) -> np.ndarray:
  w1, x1, y1, z1 = q1
  w2, x2, y2, z2 = q2
  return np.array([
    w1 * w2 - x1 * x2 - y1 * y2 - z1 * z2,
    w1 * x2 + x1 * w2 + y1 * z2 - z1 * y2,
    w1 * y2 - x1 * z2 + y1 * w2 + z1 * x2,
    w1 * z2 + x1 * y2 - y1 * x2 + z1 * w2,
  ])


def rotate_vector(q: np.ndarray, v: np.ndarray) -> np.ndarray:
  qn = normalize(q)
  vq = np.array([0.0, *v])
  qi = np.array([qn[0], -qn[1], -qn[2], -qn[3]])
  return multiply(multiply(qn, vq), qi)[1:]


def omega_matrix(omega: np.ndarray) -> np.ndarray:
  wx, wy, wz = omega
  return 0.5 * np.array([
    [0.0, -wx, -wy, -wz],
    [wx, 0.0, wz, -wy],
    [wy, -wz, 0.0, wx],
    [wz, wy, -wx, 0.0],
  ])


def derivative(q: np.ndarray, omega: np.ndarray) -> np.ndarray:
  return omega_matrix(omega) @ normalize(q)
