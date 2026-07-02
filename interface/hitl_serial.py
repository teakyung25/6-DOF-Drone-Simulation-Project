"""Serial HITL interface stub."""

from interface.message_format import HITLMessage


class HITLSerial:
  def __init__(self, port: str, baudrate: int = 115200) -> None:
    self.port = port
    self.baudrate = baudrate
    self._connected = False

  def connect(self) -> None:
    self._connected = True

  def send(self, message: HITLMessage) -> None:
    if not self._connected:
      raise RuntimeError("Serial HITL not connected")
    _ = message.encode()

  def close(self) -> None:
    self._connected = False
