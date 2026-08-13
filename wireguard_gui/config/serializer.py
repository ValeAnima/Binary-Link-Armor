from __future__ import annotations

from wireguard_gui.errors import AppError

from .models import (
    ConfigLine,
    ConfigSection,
    LineKind,
    TunnelConfig,
)


def serialize_config(config: TunnelConfig) -> str:
    output: list[str] = []

    output.extend(
        serialize_line(line)
        for line in config.preamble
    )

    if output and output[-1] != "":
        output.append("")

    output.append("[Interface]")
    output.extend(serialize_section(config.interface))

    for peer in config.peers:
        if output and output[-1] != "":
            output.append("")

        output.append("[Peer]")
        output.extend(serialize_section(peer))

    text = "\n".join(output)

    if config.trailing_newline:
        text += "\n"

    return text


def serialize_section(
    section: ConfigSection,
) -> list[str]:
    return [
        serialize_line(line)
        for line in section.lines
    ]


def serialize_line(line: ConfigLine) -> str:
    if line.kind is LineKind.BLANK:
        return line.raw

    if line.kind is LineKind.COMMENT:
        return line.raw

    if line.kind is LineKind.OPTION:
        return f"{line.key} = {line.value}"

    raise AppError(
        "serializer.unsupported_line_type",
        message_params={
            "kind": repr(line.kind),
        },
    )