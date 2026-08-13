from dataclasses import dataclass, field


@dataclass
class Peer:
    public_key: str
    endpoint: str = ""
    allowed_ips: str = ""
    latest_handshake: int = 0
    rx_bytes: int = 0
    tx_bytes: int = 0
    persistent_keepalive: int = 0


@dataclass
class Tunnel:
    name: str
    active: bool = False
    interface_address: str = ""
    latest_handshake: int = 0
    rx_bytes: int = 0
    tx_bytes: int = 0
    error: str = ""
    peers: list[Peer] = field(default_factory=list)