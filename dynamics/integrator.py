"""Numerical integration routines."""

import numpy as np

from dynamics import quaternion as quat
from dynamics.rigid_body import rotational_acceleration, translational_acceleration
from plant.state import State


def rk4_step(
  state: State,
  forces_body: np.ndarray,
  torques_body: np.ndarray,
  dt: float,
  mass: float,
  inertia: np.ndarray,
  gravity: float,
) -> State:
  def derivatives(s: State) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    acc = translational_acceleration(forces_body, mass, s.q, gravity)
    alpha = rotational_acceleration(torques_body, s.omega, inertia)
    q_dot = quat.derivative(s.q, s.omega)
    return s.v, acc, q_dot, alpha

  k1 = derivatives(state)
  k2 = derivatives(_apply_delta(state, k1, dt * 0.5))
  k3 = derivatives(_apply_delta(state, k2, dt * 0.5))
  k4 = derivatives(_apply_delta(state, k3, dt))

  pos = state.pos + (dt / 6.0) * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0])
  vel = state.v + (dt / 6.0) * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])
  q = quat.normalize(state.q + (dt / 6.0) * (k1[2] + 2 * k2[2] + 2 * k3[2] + k4[2]))
  omega = state.omega + (dt / 6.0) * (k1[3] + 2 * k2[3] + 2 * k3[3] + k4[3])
  return State(pos=pos, v=vel, q=q, omega=omega)


def _apply_delta(state: State, k: tuple[np.ndarray, ...], dt: float) -> State:
  return State(
    pos=state.pos + k[0] * dt,
    v=state.v + k[1] * dt,
    q=quat.normalize(state.q + k[2] * dt),
    omega=state.omega + k[3] * dt,
  )
