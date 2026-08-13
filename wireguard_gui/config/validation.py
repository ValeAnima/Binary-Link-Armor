from __future__ import annotations

import base64
import binascii
import ipaddress
import re
from dataclasses import dataclass, field
from enum import Enum

from .models import PeerConfig, TunnelConfig


TUNNEL_NAME_PATTERN = re.compile(
    r"^[A-Za-z0-9_.-]{1,15}$"
)


class ValidationSeverity(str, Enum):
    ERROR = "error"
    WARNING = "warning"


@dataclass(frozen=True)
class ValidationIssue:
    severity: ValidationSeverity
    message_key: str
    message_params: dict[str, object] = field(
        default_factory=dict
    )
    field: str = ""
    peer_index: int | None = None


def validate_config(
    config: TunnelConfig,
) -> list[ValidationIssue]:
    issues: list[ValidationIssue] = []

    if config.name:
        issues.extend(validate_tunnel_name(config.name))

    issues.extend(validate_interface(config))

    for index, peer in enumerate(config.peers):
        issues.extend(
            validate_peer(
                peer,
                peer_index=index,
            )
        )

    return issues


def validate_tunnel_name(
    name: str,
) -> list[ValidationIssue]:
    if TUNNEL_NAME_PATTERN.fullmatch(name):
        return []

    return [
        ValidationIssue(
            severity=ValidationSeverity.ERROR,
            field="name",
            message_key="validation.tunnel_name",
        )
    ]


def validate_interface(
    config: TunnelConfig,
) -> list[ValidationIssue]:
    issues: list[ValidationIssue] = []
    interface = config.interface

    if not interface.private_key:
        issues.append(
            ValidationIssue(
                severity=ValidationSeverity.ERROR,
                field="interface.private_key",
                message_key="validation.interface_private_key_missing",
            )
        )
    elif not is_valid_wireguard_key(
        interface.private_key
    ):
        issues.append(
            ValidationIssue(
                severity=ValidationSeverity.ERROR,
                field="interface.private_key",
                message_key="validation.interface_private_key_invalid",
            )
        )

    if not interface.addresses:
        issues.append(
            ValidationIssue(
                severity=ValidationSeverity.WARNING,
                field="interface.addresses",
                message_key="validation.interface_address_missing",
            )
        )

    for address in interface.addresses:
        if not is_valid_network(address):
            issues.append(
                ValidationIssue(
                    severity=ValidationSeverity.ERROR,
                    field="interface.addresses",
                    message_key="validation.interface_address_invalid",
                    message_params={"address": address},
                )
            )

    for dns_server in interface.dns_servers:
        if not is_valid_ip_or_hostname(dns_server):
            issues.append(
                ValidationIssue(
                    severity=ValidationSeverity.ERROR,
                    field="interface.dns_servers",
                    message_key="validation.interface_dns_invalid",
                    message_params={"dns": dns_server},
                )
            )

    listen_port_value = interface.get_first(
        "ListenPort"
    )

    if listen_port_value:
        if (
            interface.listen_port is None
            or not 1 <= interface.listen_port <= 65535
        ):
            issues.append(
                ValidationIssue(
                    severity=ValidationSeverity.ERROR,
                    field="interface.listen_port",
                    message_key="validation.interface_listen_port",
                )
            )

    mtu_value = interface.get_first("MTU")

    if mtu_value:
        if (
            interface.mtu is None
            or not 576 <= interface.mtu <= 65535
        ):
            issues.append(
                ValidationIssue(
                    severity=ValidationSeverity.ERROR,
                    field="interface.mtu",
                    message_key="validation.interface_mtu",
                )
            )

    return issues


def validate_peer(
    peer: PeerConfig,
    *,
    peer_index: int,
) -> list[ValidationIssue]:
    issues: list[ValidationIssue] = []
    display_number = peer_index + 1

    if not peer.public_key:
        issues.append(
            ValidationIssue(
                severity=ValidationSeverity.ERROR,
                field="peer.public_key",
                peer_index=peer_index,
                message_key="validation.peer_public_key_missing",
                message_params={"peer": display_number},
            )
        )
    elif not is_valid_wireguard_key(
        peer.public_key
    ):
        issues.append(
            ValidationIssue(
                severity=ValidationSeverity.ERROR,
                field="peer.public_key",
                peer_index=peer_index,
                message_key="validation.peer_public_key_invalid",
                message_params={"peer": display_number},
            )
        )

    if (
        peer.preshared_key
        and not is_valid_wireguard_key(
            peer.preshared_key
        )
    ):
        issues.append(
            ValidationIssue(
                severity=ValidationSeverity.ERROR,
                field="peer.preshared_key",
                peer_index=peer_index,
                message_key="validation.peer_preshared_key_invalid",
                message_params={"peer": display_number},
            )
        )

    if not peer.allowed_ips:
        issues.append(
            ValidationIssue(
                severity=ValidationSeverity.WARNING,
                field="peer.allowed_ips",
                peer_index=peer_index,
                message_key="validation.peer_allowed_missing",
                message_params={"peer": display_number},
            )
        )

    for allowed_ip in peer.allowed_ips:
        if not is_valid_network(allowed_ip):
            issues.append(
                ValidationIssue(
                    severity=ValidationSeverity.ERROR,
                    field="peer.allowed_ips",
                    peer_index=peer_index,
                    message_key="validation.peer_allowed_invalid",
                    message_params={
                        "peer": display_number,
                        "value": allowed_ip,
                    },
                )
            )

    if (
        peer.endpoint
        and not is_valid_endpoint(peer.endpoint)
    ):
        issues.append(
            ValidationIssue(
                severity=ValidationSeverity.ERROR,
                field="peer.endpoint",
                peer_index=peer_index,
                message_key="validation.peer_endpoint_invalid",
                message_params={"peer": display_number},
            )
        )

    keepalive_value = peer.get_first(
        "PersistentKeepalive"
    )

    if keepalive_value:
        if (
            peer.persistent_keepalive is None
            or not 0
            <= peer.persistent_keepalive
            <= 65535
        ):
            issues.append(
                ValidationIssue(
                    severity=ValidationSeverity.ERROR,
                    field="peer.persistent_keepalive",
                    peer_index=peer_index,
                    message_key="validation.peer_keepalive_invalid",
                    message_params={"peer": display_number},
                )
            )

    return issues


def has_errors(
    issues: list[ValidationIssue],
) -> bool:
    return any(
        issue.severity is ValidationSeverity.ERROR
        for issue in issues
    )


def is_valid_wireguard_key(value: str) -> bool:
    value = value.strip()

    if len(value) != 44:
        return False

    try:
        decoded = base64.b64decode(
            value,
            validate=True,
        )
    except (ValueError, binascii.Error):
        return False

    return len(decoded) == 32


def is_valid_network(value: str) -> bool:
    try:
        ipaddress.ip_network(
            value.strip(),
            strict=False,
        )
    except ValueError:
        return False

    return True


def is_valid_ip_or_hostname(value: str) -> bool:
    value = value.strip()

    try:
        ipaddress.ip_address(value)
        return True
    except ValueError:
        pass

    hostname_pattern = re.compile(
        r"^(?=.{1,253}$)"
        r"(?:"
        r"[A-Za-z0-9]"
        r"(?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?"
        r"\.)*"
        r"[A-Za-z0-9]"
        r"(?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?$"
    )

    return bool(hostname_pattern.fullmatch(value))


def is_valid_endpoint(value: str) -> bool:
    value = value.strip()

    ipv6_match = re.fullmatch(
        r"\[([^\]]+)\]:(\d+)",
        value,
    )

    if ipv6_match:
        host = ipv6_match.group(1)
        port_text = ipv6_match.group(2)

        try:
            ipaddress.IPv6Address(host)
        except ValueError:
            return False

        return is_valid_port(port_text)

    if ":" not in value:
        return False

    host, port_text = value.rsplit(":", 1)

    if not host or not is_valid_port(port_text):
        return False

    return is_valid_ip_or_hostname(host)


def is_valid_port(value: str) -> bool:
    try:
        port = int(value)
    except ValueError:
        return False

    return 1 <= port <= 65535