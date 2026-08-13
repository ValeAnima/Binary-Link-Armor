from __future__ import annotations

from dataclasses import dataclass
from ipaddress import ip_interface

from wireguard_gui.errors import AppError

from wireguard_gui.backend.wireguard import (
    generate_private_key,
    generate_public_key,
)
from wireguard_gui.config import (
    TunnelConfig,
    parse_config,
    serialize_config,
)


@dataclass
class ProvisionedClient:
    server_config: str
    client_config: str
    client_private_key: str
    client_public_key: str
    server_public_key: str


def _peer_host_route(
    address: str,
) -> str:
    interface = ip_interface(address)

    prefix = (
        32
        if interface.version == 4
        else 128
    )

    return f"{interface.ip}/{prefix}"


def provision_client(
    *,
    server_config_text: str,
    client_name: str,
    client_address: str,
    endpoint: str,
    client_allowed_ips: list[str],
    dns_servers: list[str] | None = None,
    persistent_keepalive: int | None = 25,
) -> ProvisionedClient:
    server = parse_config(
        server_config_text,
        name="server",
    )

    server_private_key = (
        server.interface.private_key.strip()
    )

    if not server_private_key:
        raise AppError(
            "provisioning.server_private_key_missing"
        )

    server_public_key = generate_public_key(
        server_private_key
    )

    client_private_key = generate_private_key()
    client_public_key = generate_public_key(
        client_private_key
    )

    # Peer klienta po stronie serwera.
    server_peer = server.add_peer()
    server_peer.public_key = client_public_key
    server_peer.allowed_ips = [
        _peer_host_route(client_address)
    ]

    # Osobna konfiguracja klienta.
    client = TunnelConfig(
        name=client_name
    )

    client.interface.private_key = (
        client_private_key
    )
    client.interface.addresses = [
        client_address
    ]

    if dns_servers:
        client.interface.dns_servers = (
            dns_servers
        )

    client_peer = client.add_peer()
    client_peer.public_key = server_public_key
    client_peer.endpoint = endpoint
    client_peer.allowed_ips = (
        client_allowed_ips
    )

    if persistent_keepalive is not None:
        client_peer.persistent_keepalive = (
            persistent_keepalive
        )

    return ProvisionedClient(
        server_config=serialize_config(server),
        client_config=serialize_config(client),
        client_private_key=client_private_key,
        client_public_key=client_public_key,
        server_public_key=server_public_key,
    )


def revoke_peer_from_server_config(
    *,
    server_config_text: str,
    public_key: str,
) -> str:
    target_key = public_key.strip()

    if not target_key:
        raise ValueError(
            "Peer public key cannot be empty."
        )

    server = parse_config(
        server_config_text,
        name="server",
    )

    matching_peers = [
        peer
        for peer in server.peers
        if peer.public_key.strip() == target_key
    ]

    if not matching_peers:
        raise ValueError(
            "Peer public key was not found "
            "in the server configuration."
        )

    if len(matching_peers) > 1:
        raise ValueError(
            "Peer public key occurs more than once "
            "in the server configuration."
        )

    server.peers = [
        peer
        for peer in server.peers
        if peer.public_key.strip() != target_key
    ]

    return serialize_config(server)



def revoke_client_access(
    *,
    tunnel_name: str,
    public_key: str,
) -> dict:
    from wireguard_gui.backend.wireguard import (
        read_tunnel_config,
        restart_tunnel,
        write_tunnel_config,
    )

    server_config_text = read_tunnel_config(
        tunnel_name
    )

    updated_config = revoke_peer_from_server_config(
        server_config_text=server_config_text,
        public_key=public_key,
    )

    payload = write_tunnel_config(
        tunnel_name,
        updated_config,
    )

    restart_required = bool(
        payload.get("restart_required")
    )

    restart_payload = None

    if restart_required:
        restart_payload = restart_tunnel(
            tunnel_name
        )

    return {
        "tunnel": tunnel_name,
        "public_key": public_key,
        "revoked": True,
        "restart_required": restart_required,
        "write": payload,
        "restart": restart_payload,
    }



@dataclass
class SavedProvisionedClient:
    stored_client: object
    client_config: str
    server_payload: dict


def provision_and_save_client(
    *,
    tunnel_name: str,
    display_name: str,
    client_address: str,
    endpoint: str,
    client_allowed_ips: list[str],
    dns_servers: list[str] | None = None,
    persistent_keepalive: int | None = 25,
) -> SavedProvisionedClient:
    from wireguard_gui.backend.wireguard import (
        read_tunnel_config,
        write_tunnel_config,
    )
    from wireguard_gui.client_store import (
        delete_client,
        save_client,
    )

    server_text = read_tunnel_config(
        tunnel_name
    )

    result = provision_client(
        server_config_text=server_text,
        client_name=display_name,
        client_address=client_address,
        endpoint=endpoint,
        client_allowed_ips=client_allowed_ips,
        dns_servers=dns_servers,
        persistent_keepalive=persistent_keepalive,
    )

    stored = save_client(
        tunnel_name=tunnel_name,
        display_name=display_name,
        address=client_address,
        public_key=result.client_public_key,
        config_text=result.client_config,
    )

    try:
        payload = write_tunnel_config(
            tunnel_name,
            result.server_config,
        )
    except Exception:
        try:
            delete_client(
                tunnel_name,
                stored.client_id,
            )
        except Exception:
            pass
        raise

    return SavedProvisionedClient(
        stored_client=stored,
        client_config=result.client_config,
        server_payload=payload,
    )
