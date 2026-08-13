from __future__ import annotations

import json
import os
import re
from dataclasses import asdict, dataclass
from pathlib import Path

from wireguard_gui.errors import AppError


STORE_DIR = (
    Path.home()
    / ".local"
    / "share"
    / "binary-link-armor"
    / "clients"
)

SAFE_NAME = re.compile(
    r"[^A-Za-z0-9_.-]+"
)


@dataclass
class StoredClient:
    tunnel_name: str
    client_id: str
    display_name: str
    address: str
    public_key: str
    config_path: str


def ensure_store_dir() -> Path:
    STORE_DIR.mkdir(
        parents=True,
        exist_ok=True,
        mode=0o700,
    )

    os.chmod(STORE_DIR, 0o700)

    return STORE_DIR


def make_client_id(
    display_name: str,
) -> str:
    value = display_name.strip()

    value = SAFE_NAME.sub(
        "-",
        value,
    ).strip("-._")

    if not value:
        value = "client"

    return value[:48]


def _client_dir(
    tunnel_name: str,
    client_id: str,
) -> Path:
    tunnel_dir = (
        ensure_store_dir()
        / tunnel_name
    )

    tunnel_dir.mkdir(
        parents=True,
        exist_ok=True,
        mode=0o700,
    )

    os.chmod(
        tunnel_dir,
        0o700,
    )

    return (
        tunnel_dir
        / client_id
    )


def save_client(
    *,
    tunnel_name: str,
    display_name: str,
    address: str,
    public_key: str,
    config_text: str,
) -> StoredClient:
    client_id = make_client_id(
        display_name
    )

    directory = _client_dir(
        tunnel_name,
        client_id,
    )

    if directory.exists():
        raise AppError(
            "client_store.client_exists",
            message_params={
                "name": display_name,
            },
        )

    directory.mkdir(
        parents=True,
        mode=0o700,
    )

    os.chmod(directory, 0o700)

    config_path = (
        directory
        / "client.conf"
    )

    metadata_path = (
        directory
        / "metadata.json"
    )

    config_path.write_text(
        config_text,
        encoding="utf-8",
    )

    os.chmod(
        config_path,
        0o600,
    )

    stored = StoredClient(
        tunnel_name=tunnel_name,
        client_id=client_id,
        display_name=display_name,
        address=address,
        public_key=public_key,
        config_path=str(config_path),
    )

    metadata_path.write_text(
        json.dumps(
            asdict(stored),
            ensure_ascii=False,
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )

    os.chmod(
        metadata_path,
        0o600,
    )

    return stored


def load_client_config(
    tunnel_name: str,
    client_id: str,
) -> str:
    path = (
        _client_dir(
            tunnel_name,
            client_id,
        )
        / "client.conf"
    )

    if not path.is_file():
        raise FileNotFoundError(
            "Nie znaleziono konfiguracji klienta."
        )

    return path.read_text(
        encoding="utf-8"
    )


def load_client(
    tunnel_name: str,
    client_id: str,
) -> StoredClient:
    path = (
        _client_dir(
            tunnel_name,
            client_id,
        )
        / "metadata.json"
    )

    if not path.is_file():
        raise FileNotFoundError(
            "Nie znaleziono klienta."
        )

    data = json.loads(
        path.read_text(
            encoding="utf-8"
        )
    )

    return StoredClient(**data)


def list_clients(
    tunnel_name: str,
) -> list[StoredClient]:
    tunnel_dir = (
        ensure_store_dir()
        / tunnel_name
    )

    if not tunnel_dir.is_dir():
        return []

    clients: list[StoredClient] = []

    for directory in sorted(
        tunnel_dir.iterdir(),
        key=lambda item: item.name.casefold(),
    ):
        if not directory.is_dir():
            continue

        metadata = (
            directory
            / "metadata.json"
        )

        if not metadata.is_file():
            continue

        try:
            data = json.loads(
                metadata.read_text(
                    encoding="utf-8"
                )
            )
            clients.append(
                StoredClient(**data)
            )
        except (
            OSError,
            ValueError,
            TypeError,
        ):
            continue

    return clients


def delete_client(
    tunnel_name: str,
    client_id: str,
) -> None:
    directory = _client_dir(
        tunnel_name,
        client_id,
    )

    if not directory.is_dir():
        raise FileNotFoundError(
            "Nie znaleziono klienta."
        )

    for path in directory.iterdir():
        if path.is_file():
            path.unlink()

    directory.rmdir()

    tunnel_dir = directory.parent

    try:
        tunnel_dir.rmdir()
    except OSError:
        pass


def rename_client(
    tunnel_name: str,
    client_id: str,
    new_display_name: str,
) -> StoredClient:
    display_name = new_display_name.strip()

    if not display_name:
        raise ValueError("Client name cannot be empty.")

    directory = _client_dir(
        tunnel_name,
        client_id,
    )

    metadata_path = directory / "metadata.json"

    if not metadata_path.is_file():
        raise FileNotFoundError(
            "Client metadata not found."
        )

    client = load_client(
        tunnel_name,
        client_id,
    )

    client.display_name = display_name

    metadata_path.write_text(
        json.dumps(
            asdict(client),
            ensure_ascii=False,
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )

    os.chmod(
        metadata_path,
        0o600,
    )

    return client
