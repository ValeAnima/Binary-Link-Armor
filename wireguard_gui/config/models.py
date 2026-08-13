from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum


class LineKind(str, Enum):
    BLANK = "blank"
    COMMENT = "comment"
    OPTION = "option"


@dataclass
class ConfigLine:
    kind: LineKind
    raw: str = ""
    key: str = ""
    value: str = ""

    @classmethod
    def blank(cls, raw: str = "") -> "ConfigLine":
        return cls(
            kind=LineKind.BLANK,
            raw=raw,
        )

    @classmethod
    def comment(cls, raw: str) -> "ConfigLine":
        return cls(
            kind=LineKind.COMMENT,
            raw=raw,
        )

    @classmethod
    def option(
        cls,
        key: str,
        value: str,
    ) -> "ConfigLine":
        return cls(
            kind=LineKind.OPTION,
            key=key.strip(),
            value=value.strip(),
        )


@dataclass
class ConfigSection:
    lines: list[ConfigLine] = field(default_factory=list)

    def get_all(self, key: str) -> list[str]:
        normalized_key = key.casefold()

        return [
            line.value
            for line in self.lines
            if (
                line.kind is LineKind.OPTION
                and line.key.casefold() == normalized_key
            )
        ]

    def get_first(
        self,
        key: str,
        default: str = "",
    ) -> str:
        values = self.get_all(key)

        if not values:
            return default

        return values[0]

    def has_option(self, key: str) -> bool:
        return bool(self.get_all(key))

    def remove_option(self, key: str) -> None:
        normalized_key = key.casefold()

        self.lines = [
            line
            for line in self.lines
            if not (
                line.kind is LineKind.OPTION
                and line.key.casefold() == normalized_key
            )
        ]

    def set_single(
        self,
        key: str,
        value: str | None,
    ) -> None:
        normalized_key = key.casefold()
        matching_indexes = [
            index
            for index, line in enumerate(self.lines)
            if (
                line.kind is LineKind.OPTION
                and line.key.casefold() == normalized_key
            )
        ]

        if value is None or not value.strip():
            self.remove_option(key)
            return

        new_line = ConfigLine.option(key, value)

        if not matching_indexes:
            self.lines.append(new_line)
            return

        first_index = matching_indexes[0]
        self.lines[first_index] = new_line

        for index in reversed(matching_indexes[1:]):
            del self.lines[index]

    def set_multiple(
        self,
        key: str,
        values: list[str],
    ) -> None:
        normalized_values = [
            value.strip()
            for value in values
            if value.strip()
        ]

        normalized_key = key.casefold()
        matching_indexes = [
            index
            for index, line in enumerate(self.lines)
            if (
                line.kind is LineKind.OPTION
                and line.key.casefold() == normalized_key
            )
        ]

        if matching_indexes:
            insertion_index = matching_indexes[0]

            for index in reversed(matching_indexes):
                del self.lines[index]
        else:
            insertion_index = len(self.lines)

        for offset, value in enumerate(normalized_values):
            self.lines.insert(
                insertion_index + offset,
                ConfigLine.option(key, value),
            )


@dataclass
class InterfaceConfig(ConfigSection):
    @property
    def private_key(self) -> str:
        return self.get_first("PrivateKey")

    @private_key.setter
    def private_key(self, value: str) -> None:
        self.set_single("PrivateKey", value)

    @property
    def addresses(self) -> list[str]:
        return split_comma_values(self.get_all("Address"))

    @addresses.setter
    def addresses(self, values: list[str]) -> None:
        joined = join_comma_values(values)
        self.set_single("Address", joined or None)

    @property
    def dns_servers(self) -> list[str]:
        return split_comma_values(self.get_all("DNS"))

    @dns_servers.setter
    def dns_servers(self, values: list[str]) -> None:
        joined = join_comma_values(values)
        self.set_single("DNS", joined or None)

    @property
    def listen_port(self) -> int | None:
        return parse_optional_integer(
            self.get_first("ListenPort")
        )

    @listen_port.setter
    def listen_port(self, value: int | None) -> None:
        self.set_single(
            "ListenPort",
            str(value) if value is not None else None,
        )

    @property
    def mtu(self) -> int | None:
        return parse_optional_integer(
            self.get_first("MTU")
        )

    @mtu.setter
    def mtu(self, value: int | None) -> None:
        self.set_single(
            "MTU",
            str(value) if value is not None else None,
        )

    @property
    def table(self) -> str:
        return self.get_first("Table")

    @table.setter
    def table(self, value: str) -> None:
        self.set_single("Table", value or None)

    @property
    def pre_up(self) -> list[str]:
        return self.get_all("PreUp")

    @pre_up.setter
    def pre_up(self, values: list[str]) -> None:
        self.set_multiple("PreUp", values)

    @property
    def post_up(self) -> list[str]:
        return self.get_all("PostUp")

    @post_up.setter
    def post_up(self, values: list[str]) -> None:
        self.set_multiple("PostUp", values)

    @property
    def pre_down(self) -> list[str]:
        return self.get_all("PreDown")

    @pre_down.setter
    def pre_down(self, values: list[str]) -> None:
        self.set_multiple("PreDown", values)

    @property
    def post_down(self) -> list[str]:
        return self.get_all("PostDown")

    @post_down.setter
    def post_down(self, values: list[str]) -> None:
        self.set_multiple("PostDown", values)


@dataclass
class PeerConfig(ConfigSection):
    @property
    def public_key(self) -> str:
        return self.get_first("PublicKey")

    @public_key.setter
    def public_key(self, value: str) -> None:
        self.set_single("PublicKey", value)

    @property
    def preshared_key(self) -> str:
        return self.get_first("PresharedKey")

    @preshared_key.setter
    def preshared_key(self, value: str) -> None:
        self.set_single("PresharedKey", value or None)

    @property
    def endpoint(self) -> str:
        return self.get_first("Endpoint")

    @endpoint.setter
    def endpoint(self, value: str) -> None:
        self.set_single("Endpoint", value or None)

    @property
    def allowed_ips(self) -> list[str]:
        return split_comma_values(
            self.get_all("AllowedIPs")
        )

    @allowed_ips.setter
    def allowed_ips(self, values: list[str]) -> None:
        joined = join_comma_values(values)
        self.set_single("AllowedIPs", joined or None)

    @property
    def persistent_keepalive(self) -> int | None:
        return parse_optional_integer(
            self.get_first("PersistentKeepalive")
        )

    @persistent_keepalive.setter
    def persistent_keepalive(
        self,
        value: int | None,
    ) -> None:
        self.set_single(
            "PersistentKeepalive",
            str(value) if value is not None else None,
        )


@dataclass
class TunnelConfig:
    name: str = ""
    preamble: list[ConfigLine] = field(default_factory=list)
    interface: InterfaceConfig = field(
        default_factory=InterfaceConfig
    )
    peers: list[PeerConfig] = field(default_factory=list)
    trailing_newline: bool = True

    def add_peer(self) -> PeerConfig:
        peer = PeerConfig()
        self.peers.append(peer)
        return peer


def parse_optional_integer(value: str) -> int | None:
    value = value.strip()

    if not value:
        return None

    try:
        return int(value)
    except ValueError:
        return None


def split_comma_values(values: list[str]) -> list[str]:
    result: list[str] = []

    for value in values:
        result.extend(
            part.strip()
            for part in value.split(",")
            if part.strip()
        )

    return result


def join_comma_values(values: list[str]) -> str:
    return ", ".join(
        value.strip()
        for value in values
        if value.strip()
    )