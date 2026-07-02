"""UDP HITL interface stub."""

import socket

from interface.message_format import HITLMessage


class HITLUDP:
  def __init__(self, host: str = "127.0.0.1", port: int = 5000) -> None:
    self.host = host
    self.port = port
    self._sock: socket.socket | None = None

  def connect(self) -> None:
    self._sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

  def send(self, message: HITLMessage) -> None:
    if self._sock is None:
      raise RuntimeError("UDP HITL not connected")
    self._sock.sendto(message.encode(), (self.host, self.port))

  def close(self) -> None:
    if self._sock:
      self._sock.close()
      self._sock = None
