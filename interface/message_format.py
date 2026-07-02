"""HITL message serialization."""

import json
from dataclasses import asdict, dataclass

import numpy as np


@dataclass
class HITLMessage:
  timestamp: float
  gyro: list[float]
  accel: list[float]
  motor_cmd: list[float]

  def encode(self) -> bytes:
    return json.dumps(asdict(self)).encode("utf-8")

  @classmethod
  def decode(cls, data: bytes) -> "HITLMessage":
    payload = json.loads(data.decode("utf-8"))
    return cls(**payload)

  @classmethod
  def from_arrays(
    cls,
    timestamp: float,
    gyro: np.ndarray,
    accel: np.ndarray,
    motor_cmd: np.ndarray,
  ) -> "HITLMessage":
    return cls(
      timestamp=timestamp,
      gyro=gyro.tolist(),
      accel=accel.tolist(),
      motor_cmd=motor_cmd.tolist(),
    )
