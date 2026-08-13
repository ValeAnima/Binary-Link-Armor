from __future__ import annotations

import json
import subprocess
from typing import Any

from wireguard_gui.errors import AppError

from .models import Peer, Tunnel


HELPER_PATH = "/usr/libexec/binary-link-armor-helper"


class WireGuardError(AppError):
    pass


def validate_tunnel_name(name: str) -> None:
    allowed = set(
        "abcdefghijklmnopqrstuvwxyz"
        "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        "0123456789_.-"
    )

    if (
        not name
        or len(name) > 15
        or any(
            character not in allowed
            for character in name
        )
    ):
        raise WireGuardError(
            "backend.invalid_tunnel_name"
        )


def run_helper(
    operation: str,
    tunnel_name: str | None = None,
    *,
    extra_args: list[str] | None = None,
    input_text: str | None = None,
    timeout: int = 60,
) -> dict[str, Any]:
    command = [
        "pkexec",
        HELPER_PATH,
        operation,
    ]

    if tunnel_name is not None:
        validate_tunnel_name(tunnel_name)
        command.append(tunnel_name)

    if extra_args:
        command.extend(extra_args)

    try:
        result = subprocess.run(
            command,
            input=input_text,
            capture_output=True,
            text=True,
            timeout=timeout,
            check=False,
        )
    except subprocess.TimeoutExpired as exc:
        raise WireGuardError(
            "backend.timeout"
        ) from exc
    except FileNotFoundError as exc:
        raise WireGuardError(
            "backend.pkexec_missing"
        ) from exc

    stdout = result.stdout.strip()
    stderr = result.stderr.strip()

    if result.returncode == 126:
        raise WireGuardError(
            "backend.authorization_cancelled"
        )

    if result.returncode == 127:
        raise WireGuardError(
            "backend.authorization_failed",
            detail=stderr,
        )

    if not stdout:
        raise WireGuardError(
            "backend.helper_no_response",
            detail=stderr,
        )

    try:
        payload = json.loads(stdout)
    except json.JSONDecodeError as exc:
        raise WireGuardError(
            "backend.helper_invalid_json"
        ) from exc

    if not isinstance(payload, dict):
        raise WireGuardError(
            "backend.helper_invalid_format"
        )

    if not payload.get("ok"):
        raise WireGuardError(
            "backend.operation_failed",
            detail=str(
                payload.get(
                    "error",
                    "",
                )
            ),
        )

    return payload


def list_tunnel_names() -> list[str]:
    payload = run_helper("list")
    tunnels = payload.get("tunnels", [])

    if not isinstance(tunnels, list):
        raise WireGuardError(
            "backend.invalid_tunnel_list"
        )

    result: list[str] = []

    for name in tunnels:
        tunnel_name = str(name)

        try:
            validate_tunnel_name(
                tunnel_name
            )
        except WireGuardError:
            continue

        result.append(tunnel_name)

    return result


def parse_peers(
    dump: str,
) -> list[Peer]:
    lines = dump.strip().splitlines()

    if len(lines) <= 1:
        return []

    peers: list[Peer] = []

    for line in lines[1:]:
        fields = line.split("\t")

        if len(fields) < 8:
            continue

        try:
            handshake = int(fields[4])
            rx_bytes = int(fields[5])
            tx_bytes = int(fields[6])

            keepalive_text = fields[7]

            if keepalive_text == "off":
                keepalive = 0
            else:
                keepalive = int(keepalive_text)

        except ValueError:
            continue

        endpoint = fields[2]
        allowed_ips = fields[3]

        if endpoint == "(none)":
            endpoint = ""

        if allowed_ips == "(none)":
            allowed_ips = ""

        peers.append(
            Peer(
                public_key=fields[0],
                endpoint=endpoint,
                allowed_ips=allowed_ips,
                latest_handshake=handshake,
                rx_bytes=rx_bytes,
                tx_bytes=tx_bytes,
                persistent_keepalive=keepalive,
            )
        )

    return peers


def parse_dump(
    dump: str,
) -> tuple[int, int, int]:
    peers = parse_peers(dump)

    if not peers:
        return 0, 0, 0

    total_rx = sum(
        peer.rx_bytes
        for peer in peers
    )
    total_tx = sum(
        peer.tx_bytes
        for peer in peers
    )

    newest_handshake = max(
        (
            peer.latest_handshake
            for peer in peers
        ),
        default=0,
    )

    return (
        total_rx,
        total_tx,
        newest_handshake,
    )


def get_interface_address(
    name: str,
) -> str:
    validate_tunnel_name(name)

    try:
        result = subprocess.run(
            [
                "ip",
                "-brief",
                "address",
                "show",
                "dev",
                name,
            ],
            capture_output=True,
            text=True,
            timeout=5,
            check=False,
        )
    except (
        subprocess.TimeoutExpired,
        FileNotFoundError,
    ):
        return ""

    if result.returncode != 0:
        return ""

    columns = result.stdout.split()

    if len(columns) >= 3:
        return " ".join(
            columns[2:]
        )

    return ""


def get_tunnel(
    name: str,
) -> Tunnel:
    validate_tunnel_name(name)

    payload = run_helper(
        "status",
        name,
    )

    active = bool(
        payload.get(
            "active",
            False,
        )
    )

    tunnel = Tunnel(
        name=name,
        active=active,
    )

    if not active:
        return tunnel

    tunnel.interface_address = (
        get_interface_address(name)
    )

    dump = str(
        payload.get(
            "dump",
            "",
        )
    )

    tunnel.peers = parse_peers(
        dump
    )

    (
        tunnel.rx_bytes,
        tunnel.tx_bytes,
        tunnel.latest_handshake,
    ) = parse_dump(dump)

    return tunnel


def get_all_tunnels() -> list[Tunnel]:
    payload = run_helper(
        "snapshot"
    )

    raw_tunnels = payload.get(
        "tunnels",
        [],
    )

    if not isinstance(
        raw_tunnels,
        list,
    ):
        raise WireGuardError(
            "backend.invalid_snapshot"
        )

    tunnels: list[Tunnel] = []

    for raw_tunnel in raw_tunnels:
        if not isinstance(
            raw_tunnel,
            dict,
        ):
            continue

        name = str(
            raw_tunnel.get(
                "name",
                "",
            )
        )

        try:
            validate_tunnel_name(name)
        except WireGuardError:
            continue

        active = bool(
            raw_tunnel.get(
                "active",
                False,
            )
        )

        address = str(
            raw_tunnel.get(
                "address",
                "",
            )
        )

        dump = str(
            raw_tunnel.get(
                "dump",
                "",
            )
        )

        tunnel = Tunnel(
            name=name,
            active=active,
            interface_address=address,
        )

        if active:
            tunnel.peers = parse_peers(
                dump
            )

            (
                tunnel.rx_bytes,
                tunnel.tx_bytes,
                tunnel.latest_handshake,
            ) = parse_dump(dump)

        tunnels.append(tunnel)

    return tunnels


def connect_tunnel(
    name: str,
) -> None:
    validate_tunnel_name(name)

    run_helper(
        "up",
        name,
    )


def disconnect_tunnel(
    name: str,
) -> None:
    validate_tunnel_name(name)

    run_helper(
        "down",
        name,
    )


def restart_tunnel(
    name: str,
) -> dict[str, Any]:
    validate_tunnel_name(name)

    return run_helper(
        "restart",
        name,
        timeout=90,
    )


def read_tunnel_config(
    name: str,
) -> str:
    validate_tunnel_name(name)

    payload = run_helper(
        "read-config",
        name,
    )

    config = payload.get(
        "config"
    )

    if not isinstance(
        config,
        str,
    ):
        raise WireGuardError(
            "backend.config_missing"
        )

    return config


def generate_private_key() -> str:
    import subprocess

    try:
        result = subprocess.run(
            ["wg", "genkey"],
            capture_output=True,
            text=True,
            timeout=5,
            check=False,
        )
    except (OSError, subprocess.SubprocessError) as exc:
        raise WireGuardError(
            "backend.private_key_generate_failed",
            detail=str(exc),
        ) from exc

    if result.returncode != 0:
        error = result.stderr.strip()
        raise WireGuardError(
            "backend.genkey_failed",
            detail=error,
        )

    private_key = result.stdout.strip()

    if not private_key:
        raise WireGuardError(
            "backend.genkey_empty"
        )

    return private_key


def generate_public_key(
    private_key: str,
) -> str:
    import subprocess

    private_key = private_key.strip()

    if not private_key:
        raise WireGuardError(
            "backend.private_key_empty"
        )

    try:
        result = subprocess.run(
            ["wg", "pubkey"],
            input=private_key + "\n",
            capture_output=True,
            text=True,
            timeout=5,
            check=False,
        )
    except (OSError, subprocess.SubprocessError) as exc:
        raise WireGuardError(
            "backend.public_key_generate_failed",
            detail=str(exc),
        ) from exc

    if result.returncode != 0:
        error = result.stderr.strip()
        raise WireGuardError(
            "backend.pubkey_failed",
            detail=error,
        )

    public_key = result.stdout.strip()

    if not public_key:
        raise WireGuardError(
            "backend.pubkey_empty"
        )

    return public_key


def create_tunnel_config(
    name: str,
    content: str,
) -> dict[str, Any]:
    validate_tunnel_name(name)

    if not content.strip():
        raise WireGuardError(
            "backend.config_empty"
        )

    if "\x00" in content:
        raise WireGuardError(
            "backend.config_nul"
        )

    return run_helper(
        "create-config",
        name,
        input_text=content,
    )


def delete_tunnel_config(
    name: str,
) -> dict[str, Any]:
    validate_tunnel_name(name)

    return run_helper(
        "delete-config",
        name,
    )


def write_tunnel_config(
    name: str,
    content: str,
) -> dict[str, Any]:
    validate_tunnel_name(name)

    if not content.strip():
        raise WireGuardError(
            "backend.config_empty"
        )

    if "\x00" in content:
        raise WireGuardError(
            "backend.config_nul"
        )

    return run_helper(
        "write-config",
        name,
        input_text=content,
    )


def restore_tunnel_backup(
    name: str,
    backup_path: str,
) -> dict[str, Any]:
    validate_tunnel_name(name)

    # Helper świadomie przyjmuje wyłącznie nazwę
    # pliku z katalogu /etc/wireguard/.backups.
    backup_filename = (
        backup_path.rsplit(
            "/",
            1,
        )[-1]
    )

    if (
        not backup_filename
        or "/" in backup_filename
        or "\\" in backup_filename
        or backup_filename in {".", ".."}
    ):
        raise WireGuardError(
            "backend.invalid_backup_name"
        )

    return run_helper(
        "restore-backup",
        name,
        extra_args=[
            backup_filename
        ],
        timeout=60,
    )