from __future__ import annotations

import base64

from wireguard_gui.config import (
    ConfigParseError,
    LineKind,
    has_errors,
    parse_config,
    serialize_config,
    validate_config,
)


def make_key(byte_value: int) -> str:
    return base64.b64encode(
        bytes([byte_value]) * 32
    ).decode("ascii")


PRIVATE_KEY = make_key(1)
PUBLIC_KEY_1 = make_key(2)
PUBLIC_KEY_2 = make_key(3)
PRESHARED_KEY = make_key(4)


def test_basic_configuration() -> None:
    source = f"""# Office VPN
[Interface]
PrivateKey = {PRIVATE_KEY}
Address = 10.11.12.5/32
DNS = 1.1.1.1, 8.8.8.8
MTU = 1420

[Peer]
PublicKey = {PUBLIC_KEY_1}
Endpoint = vpn.example.com:51820
AllowedIPs = 10.11.12.0/24
PersistentKeepalive = 25
"""

    config = parse_config(
        source,
        name="wg-office",
    )

    assert config.name == "wg-office"
    assert config.interface.private_key == PRIVATE_KEY
    assert config.interface.addresses == [
        "10.11.12.5/32"
    ]
    assert config.interface.dns_servers == [
        "1.1.1.1",
        "8.8.8.8",
    ]
    assert config.interface.mtu == 1420

    assert len(config.peers) == 1

    peer = config.peers[0]

    assert peer.public_key == PUBLIC_KEY_1
    assert peer.endpoint == "vpn.example.com:51820"
    assert peer.allowed_ips == ["10.11.12.0/24"]
    assert peer.persistent_keepalive == 25

    issues = validate_config(config)
    assert not has_errors(issues), issues

    print("PASS: basic configuration")


def test_multiple_peers() -> None:
    source = f"""[Interface]
PrivateKey = {PRIVATE_KEY}
Address = 10.100.100.2/24

[Peer]
PublicKey = {PUBLIC_KEY_1}
AllowedIPs = 10.100.100.1/32
Endpoint = 192.0.2.10:51820

[Peer]
PublicKey = {PUBLIC_KEY_2}
PresharedKey = {PRESHARED_KEY}
AllowedIPs = 10.100.100.3/32, 192.168.50.0/24
Endpoint = [2001:db8::1]:51821
PersistentKeepalive = 25
"""

    config = parse_config(
        source,
        name="wg0",
    )

    assert len(config.peers) == 2

    assert config.peers[0].allowed_ips == [
        "10.100.100.1/32"
    ]

    assert config.peers[1].allowed_ips == [
        "10.100.100.3/32",
        "192.168.50.0/24",
    ]

    issues = validate_config(config)
    assert not has_errors(issues), issues

    print("PASS: multiple peers")


def test_comments_and_unknown_options() -> None:
    source = f"""# Generated for Binary Link Armor
; second comment

[Interface]
PrivateKey = {PRIVATE_KEY}
Address = 10.20.30.40/32
CustomOption = preserve-me

# Command executed before tunnel start
PreUp = echo preparing
PostUp = echo active

[Peer]
# Main gateway
PublicKey = {PUBLIC_KEY_1}
AllowedIPs = 0.0.0.0/0, ::/0
ExperimentalSetting = enabled
"""

    config = parse_config(
        source,
        name="custom",
    )

    assert config.preamble[0].kind is LineKind.COMMENT
    assert config.interface.get_first(
        "CustomOption"
    ) == "preserve-me"
    assert config.interface.pre_up == [
        "echo preparing"
    ]
    assert config.interface.post_up == [
        "echo active"
    ]

    assert config.peers[0].get_first(
        "ExperimentalSetting"
    ) == "enabled"

    serialized = serialize_config(config)

    assert "# Generated for Binary Link Armor" in serialized
    assert "; second comment" in serialized
    assert "CustomOption = preserve-me" in serialized
    assert "ExperimentalSetting = enabled" in serialized

    print("PASS: comments and unknown options")


def test_roundtrip() -> None:
    source = f"""# Round-trip test

[Interface]
PrivateKey = {PRIVATE_KEY}
Address = 10.50.0.2/24, fd00:50::2/64
DNS = 9.9.9.9
ListenPort = 51820
Table = auto
PreUp = echo one
PreUp = echo two
UnknownInterfaceOption = untouched

[Peer]
PublicKey = {PUBLIC_KEY_1}
Endpoint = gateway.example.net:51820
AllowedIPs = 10.50.0.0/24
PersistentKeepalive = 25

[Peer]
PublicKey = {PUBLIC_KEY_2}
AllowedIPs = 172.16.0.0/16
UnknownPeerOption = untouched-too
"""

    first = parse_config(
        source,
        name="roundtrip",
    )

    serialized = serialize_config(first)

    second = parse_config(
        serialized,
        name="roundtrip",
    )

    assert first == second

    assert (
        second.interface.get_first(
            "UnknownInterfaceOption"
        )
        == "untouched"
    )

    assert (
        second.peers[1].get_first(
            "UnknownPeerOption"
        )
        == "untouched-too"
    )

    print("PASS: parse -> serialize -> parse")


def test_model_modification() -> None:
    source = f"""[Interface]
PrivateKey = {PRIVATE_KEY}
Address = 10.0.0.2/24

[Peer]
PublicKey = {PUBLIC_KEY_1}
AllowedIPs = 10.0.0.0/24
"""

    config = parse_config(
        source,
        name="modified",
    )

    config.interface.addresses = [
        "10.0.0.10/24",
        "fd00::10/64",
    ]
    config.interface.dns_servers = [
        "1.1.1.1",
        "2606:4700:4700::1111",
    ]
    config.interface.listen_port = 51830

    config.peers[0].endpoint = (
        "vpn.example.org:51830"
    )
    config.peers[0].persistent_keepalive = 25

    serialized = serialize_config(config)
    reparsed = parse_config(
        serialized,
        name="modified",
    )

    assert reparsed.interface.addresses == [
        "10.0.0.10/24",
        "fd00::10/64",
    ]
    assert reparsed.interface.listen_port == 51830
    assert (
        reparsed.peers[0].endpoint
        == "vpn.example.org:51830"
    )
    assert (
        reparsed.peers[0].persistent_keepalive
        == 25
    )

    issues = validate_config(reparsed)
    assert not has_errors(issues), issues

    print("PASS: model modification")


def test_parse_error_line_number() -> None:
    source = f"""[Interface]
PrivateKey = {PRIVATE_KEY}
This line has no equals sign
"""

    try:
        parse_config(source)
    except ConfigParseError as exc:
        assert exc.line_number == 3
        assert exc.message_key == "parser.option_expected"
    else:
        raise AssertionError(
            "Parser powinien zgłosić błąd."
        )

    print("PASS: parse error line number")


def main() -> None:
    test_basic_configuration()
    test_multiple_peers()
    test_comments_and_unknown_options()
    test_roundtrip()
    test_model_modification()
    test_parse_error_line_number()

    print("All round-trip tests passed.")


if __name__ == "__main__":
    main()