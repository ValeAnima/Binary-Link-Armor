from wireguard_gui.provisioning import (
    revoke_client_access,
)


SERVER_CONFIG = """[Interface]
PrivateKey = SERVER_PRIVATE_KEY
Address = 10.100.100.1/24

[Peer]
PublicKey = PEER_A
AllowedIPs = 10.100.100.2/32

[Peer]
PublicKey = PEER_B
AllowedIPs = 10.100.100.3/32
"""


def test_revoke_active_tunnel_restarts(
    monkeypatch,
):
    calls = []

    def fake_read(name):
        calls.append(("read", name))
        return SERVER_CONFIG

    def fake_write(name, content):
        calls.append(
            ("write", name, content)
        )

        assert "PEER_A" not in content
        assert "PEER_B" in content

        return {
            "written": True,
            "active": True,
            "restart_required": True,
        }

    def fake_restart(name):
        calls.append(("restart", name))

        return {
            "active": True,
            "restarted": True,
        }

    import wireguard_gui.backend.wireguard as wg

    monkeypatch.setattr(
        wg,
        "read_tunnel_config",
        fake_read,
    )
    monkeypatch.setattr(
        wg,
        "write_tunnel_config",
        fake_write,
    )
    monkeypatch.setattr(
        wg,
        "restart_tunnel",
        fake_restart,
    )

    result = revoke_client_access(
        tunnel_name="wg-test",
        public_key="PEER_A",
    )

    assert result["revoked"] is True
    assert result["restart_required"] is True

    assert calls[0] == (
        "read",
        "wg-test",
    )

    assert calls[-1] == (
        "restart",
        "wg-test",
    )


def test_revoke_inactive_tunnel_does_not_restart(
    monkeypatch,
):
    restarted = False

    def fake_read(name):
        return SERVER_CONFIG

    def fake_write(name, content):
        assert "PEER_A" not in content
        assert "PEER_B" in content

        return {
            "written": True,
            "active": False,
            "restart_required": False,
        }

    def fake_restart(name):
        nonlocal restarted
        restarted = True

    import wireguard_gui.backend.wireguard as wg

    monkeypatch.setattr(
        wg,
        "read_tunnel_config",
        fake_read,
    )
    monkeypatch.setattr(
        wg,
        "write_tunnel_config",
        fake_write,
    )
    monkeypatch.setattr(
        wg,
        "restart_tunnel",
        fake_restart,
    )

    result = revoke_client_access(
        tunnel_name="wg-test",
        public_key="PEER_A",
    )

    assert result["revoked"] is True
    assert result["restart_required"] is False
    assert restarted is False
