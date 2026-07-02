"""Dynamics unit tests."""

import numpy as np

from dynamics import quaternion as quat
from dynamics.rigid_body import rotational_acceleration, translational_acceleration
from plant.state import State


def test_quaternion_normalize():
  q = np.array([2.0, 0.0, 0.0, 0.0])
  n = quat.normalize(q)
  assert np.allclose(np.linalg.norm(n), 1.0)


def test_quaternion_rotate_identity():
  q = np.array([1.0, 0.0, 0.0, 0.0])
  v = np.array([1.0, 2.0, 3.0])
  assert np.allclose(quat.rotate_vector(q, v), v)


def test_translational_acceleration_hover():
  state = State.initial()
  forces = np.array([0.0, 0.0, 9.81])
  acc = translational_acceleration(forces, 1.0, state.q, 9.81)
  assert np.allclose(acc, 0.0, atol=1e-6)


def test_rotational_acceleration_no_torque():
  inertia = np.diag([0.02, 0.02, 0.04])
  alpha = rotational_acceleration(np.zeros(3), np.zeros(3), inertia)
  assert np.allclose(alpha, 0.0)
