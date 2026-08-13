from __future__ import annotations

from dataclasses import dataclass

from .models import (
    ConfigLine,
    ConfigSection,
    InterfaceConfig,
    LineKind,
    PeerConfig,
    TunnelConfig,
)


class ConfigParseError(ValueError):
    def __init__(
        self,
        message_key: str,
        *,
        message_params: dict[str, object] | None = None,
        line_number: int | None = None,
        line: str = "",
    ) -> None:
        self.message_key = message_key
        self.message_params = message_params or {}
        self.line_number = line_number
        self.line = line

        super().__init__(message_key)


@dataclass
class ParsedSectionHeader:
    name: str


def parse_config(
    text: str,
    *,
    name: str = "",
) -> TunnelConfig:
    config = TunnelConfig(
        name=name,
        trailing_newline=text.endswith("\n"),
    )

    current_section: ConfigSection | None = None
    interface_seen = False

    lines = text.splitlines()

    for line_number, raw_line in enumerate(
        lines,
        start=1,
    ):
        stripped = raw_line.strip()

        if not stripped:
            append_line(
                config,
                current_section,
                ConfigLine.blank(raw_line),
            )
            continue

        if stripped.startswith(("#", ";")):
            append_line(
                config,
                current_section,
                ConfigLine.comment(raw_line),
            )
            continue

        if stripped.startswith("["):
            header = parse_section_header(
                stripped,
                line_number=line_number,
                raw_line=raw_line,
            )

            normalized_name = header.name.casefold()

            if normalized_name == "interface":
                if interface_seen:
                    raise ConfigParseError(
                        "parser.interface_duplicate",
                        line_number=line_number,
                        line=raw_line,
                    )

                if config.peers:
                    raise ConfigParseError(
                        "parser.interface_before_peer",
                        line_number=line_number,
                        line=raw_line,
                    )

                interface_seen = True
                current_section = config.interface
                continue

            if normalized_name == "peer":
                if not interface_seen:
                    raise ConfigParseError(
                        "parser.peer_before_interface",
                        line_number=line_number,
                        line=raw_line,
                    )

                peer = PeerConfig()
                config.peers.append(peer)
                current_section = peer
                continue

            raise ConfigParseError(
                "parser.unknown_section",
                message_params={"section": header.name},
                line_number=line_number,
                line=raw_line,
            )

        if current_section is None:
            raise ConfigParseError(
                "parser.option_outside_section",
                line_number=line_number,
                line=raw_line,
            )

        option = parse_option(
            raw_line,
            line_number=line_number,
        )
        current_section.lines.append(option)

    if not interface_seen:
        raise ConfigParseError(
            "parser.interface_missing"
        )

    return config


def parse_section_header(
    stripped_line: str,
    *,
    line_number: int,
    raw_line: str,
) -> ParsedSectionHeader:
    if not stripped_line.endswith("]"):
        raise ConfigParseError(
            "parser.section_header_invalid",
            line_number=line_number,
            line=raw_line,
        )

    section_name = stripped_line[1:-1].strip()

    if not section_name:
        raise ConfigParseError(
            "parser.section_name_empty",
            line_number=line_number,
            line=raw_line,
        )

    return ParsedSectionHeader(name=section_name)


def parse_option(
    raw_line: str,
    *,
    line_number: int,
) -> ConfigLine:
    if "=" not in raw_line:
        raise ConfigParseError(
            "parser.option_expected",
            line_number=line_number,
            line=raw_line,
        )

    key, value = raw_line.split("=", 1)
    key = key.strip()
    value = value.strip()

    if not key:
        raise ConfigParseError(
            "parser.option_name_empty",
            line_number=line_number,
            line=raw_line,
        )

    return ConfigLine.option(key, value)


def append_line(
    config: TunnelConfig,
    current_section: ConfigSection | None,
    line: ConfigLine,
) -> None:
    if current_section is None:
        config.preamble.append(line)
    else:
        current_section.lines.append(line)