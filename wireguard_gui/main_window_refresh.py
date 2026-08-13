from __future__ import annotations

from PySide6.QtCore import QPropertyAnimation

from typing import TYPE_CHECKING

from wireguard_gui.backend.models import Peer, Tunnel
from wireguard_gui.backend.wireguard import (
    WireGuardError,
    get_all_tunnels,
    read_tunnel_config,
)
from wireguard_gui.config import parse_config
from wireguard_gui.widgets.peer_card import (
    PeerCard,
    format_handshake,
)
from wireguard_gui.widgets.tunnel_card import TunnelCard
from wireguard_gui.i18n import get_language, tr
from wireguard_gui.client_store import (
    list_clients,
    load_client_config,
)
from wireguard_gui.widgets.qr_dialog import (
    QrConfigDialog,
)

if TYPE_CHECKING:
    from wireguard_gui.main_window import MainWindow


def format_bytes(value: int) -> str:
    units = ["B", "KB", "MB", "GB", "TB"]
    number = float(value)

    for unit in units:
        if (
            number < 1024
            or unit == units[-1]
        ):
            if unit == "B":
                return f"{int(number)} {unit}"

            return f"{number:.1f} {unit}"

        number /= 1024

    return f"{value} B"


class MainWindowRefreshMixin:
    def refresh_tunnels(
        self: MainWindow,
    ) -> None:
        previous_selection = (
            self.selected_tunnel
        )

        self.refresh_button.setEnabled(False)
        self.global_status.setText(
            tr("global.refreshing")
        )

        try:
            tunnels = get_all_tunnels()
        except WireGuardError as exc:
            self.global_status.setText(
                tr("global.read_error")
            )
            self.show_backend_error(exc)
            return
        finally:
            self.refresh_button.setEnabled(True)

        self.tunnels = {
            tunnel.name: tunnel
            for tunnel in tunnels
        }

        if (
            previous_selection is None
            or previous_selection
            not in self.tunnels
        ):
            self.selected_tunnel = (
                tunnels[0].name
                if tunnels
                else None
            )
        else:
            self.selected_tunnel = (
                previous_selection
            )

        active_count = sum(
            1
            for tunnel in tunnels
            if tunnel.active
        )

        if active_count == 1:
            status_text = tr(
                "global.active_tunnels.one",
                count=active_count,
            )
        else:
            status_text = tr(
                "global.active_tunnels.other",
                count=active_count,
            )

        self.global_status.setText(
            f"● {status_text}"
            if active_count
            else tr("global.no_active_tunnels")
        )

        self.rebuild_tunnel_cards()
        self.display_selected_tunnel()

    def rebuild_tunnel_cards(
        self: MainWindow,
    ) -> None:
        while self.tunnels_layout.count() > 1:
            item = self.tunnels_layout.takeAt(0)
            widget = item.widget()

            if widget is not None:
                widget.deleteLater()

        self.tunnel_cards.clear()

        for tunnel in self.tunnels.values():
            card = TunnelCard(
                tunnel,
                selected=(
                    tunnel.name
                    == self.selected_tunnel
                ),
            )
            card.clicked.connect(
                self.select_tunnel
            )

            self.tunnel_cards[
                tunnel.name
            ] = card

            self.tunnels_layout.insertWidget(
                self.tunnels_layout.count() - 1,
                card,
            )

    def select_tunnel(
        self: MainWindow,
        name: str,
    ) -> None:
        if name not in self.tunnels:
            return

        self.selected_tunnel = name

        for (
            tunnel_name,
            card,
        ) in self.tunnel_cards.items():
            card.set_selected(
                tunnel_name == name
            )

        self.display_selected_tunnel()

    def display_selected_tunnel(
        self: MainWindow,
    ) -> None:
        if (
            self.selected_tunnel is None
            or self.selected_tunnel
            not in self.tunnels
        ):
            self.clear_details()
            return

        tunnel = self.tunnels[
            self.selected_tunnel
        ]

        self.tunnel_name_label.setText(
            tunnel.name
        )
        self.error_label.setText(
            tunnel.error
        )

        if tunnel.active:
            self.connection_status.setText(
                tr("tunnel.active")
                .removeprefix("●")
                .strip()
            )
            self.connection_status.setStyleSheet(
                "color: #56e39f;"
            )

            self.connection_status_dot.set_color(
                "#30b566"
            )

            if (
                self.connection_status_dot_animation.state()
                != QPropertyAnimation.State.Running
            ):
                self.connection_status_dot_animation.start()
            self.status_description.setText(
                tr("tunnel.active_description")
            )
            self.action_button.setText(
                tr("tunnel.disconnect")
            )
        else:
            self.connection_status_dot_animation.stop()
            self.connection_status_dot.set_dot_size(10.0)
            self.connection_status_dot.set_color(
                "#778392"
            )

            self.connection_status.setText(
                tr("tunnel.disconnected")
                .removeprefix("○")
                .strip()
            )
            self.connection_status.setStyleSheet(
                "color: #778392;"
            )
            self.status_description.setText(
                tr("tunnel.disconnected_description")
            )
            self.action_button.setText(
                tr("tunnel.connect")
            )

        self.action_button.setEnabled(True)
        self.edit_button.setEnabled(True)
        self.delete_button.setEnabled(True)
        self.add_device_button.setEnabled(True)

        self.address_card.set_value(
            tunnel.interface_address or "—",
            tr("metric.address"),
        )
        self.handshake_card.set_value(
            format_handshake(
                tunnel.latest_handshake
            ),
            tr("metric.handshake"),
        )
        self.rx_card.set_value(
            format_bytes(tunnel.rx_bytes),
            tr("metric.rx"),
        )
        self.tx_card.set_value(
            format_bytes(tunnel.tx_bytes),
            tr("metric.tx"),
        )

        self.rebuild_peer_cards(tunnel)

    def rebuild_peer_cards(
        self: MainWindow,
        tunnel: Tunnel,
    ) -> None:
        if not hasattr(self, "_peer_cards"):
            self._peer_cards = {}

        def remove_all_peer_cards() -> None:
            for card in self._peer_cards.values():
                self.peers_layout.removeWidget(card)
                card.deleteLater()

            self._peer_cards.clear()

        if not tunnel.active:
            try:
                config_text = read_tunnel_config(
                    tunnel.name
                )
                config = parse_config(
                    config_text,
                    name=tunnel.name,
                )

                tunnel.peers = [
                    Peer(
                        public_key=peer.public_key,
                        endpoint=peer.endpoint,
                        allowed_ips=", ".join(
                            peer.allowed_ips
                        ),
                        persistent_keepalive=(
                            peer.persistent_keepalive
                            or 0
                        ),
                    )
                    for peer in config.peers
                    if peer.public_key
                ]
            except Exception:
                tunnel.peers = []

        stored_client_list = list_clients(
            tunnel.name
        )

        stored_clients = {
            client.public_key: client
            for client in stored_client_list
        }

        if (
            not tunnel.peers
            and not stored_client_list
        ):
            remove_all_peer_cards()

            self.peers_scroll.hide()
            self.empty_state.show()
            self.empty_state.setText(
                tr("peer.active_empty")
            )
            self.peers_count_label.setText(
                tr("peer.zero")
            )
            return

        self.empty_state.hide()
        self.peers_scroll.show()

        live_public_keys = {
            peer.public_key
            for peer in tunnel.peers
        }

        visible_public_keys = (
            live_public_keys
            | set(stored_clients)
        )

        peer_count = len(
            visible_public_keys
        )

        self.peers_count_label.setText(
            tr(
                "peer.count.one"
                if peer_count == 1
                else "peer.count.other",
                count=peer_count,
            )
        )

        active_keys = set()

        def callbacks_for(stored):
            if stored is None:
                return (
                    None,
                    None,
                    None,
                    None,
                )

            action_context = (
                tunnel.name,
                stored.client_id,
                stored.display_name,
                get_language(),
                tunnel.active,
            )

            def rename_peer(
                *,
                tunnel_name=tunnel.name,
                client_id=stored.client_id,
                current_name=stored.display_name,
            ) -> None:
                self.rename_peer_client(
                    tunnel_name,
                    client_id,
                    current_name,
                )

            def show_qr(
                *,
                tunnel_name=tunnel.name,
                client_id=stored.client_id,
                display_name=stored.display_name,
            ) -> None:
                config_text = load_client_config(
                    tunnel_name,
                    client_id,
                )

                dialog = QrConfigDialog(
                    config_text,
                    f"{display_name} — WireGuard",
                    self,
                )
                dialog.exec()

            def export_config(
                *,
                tunnel_name=tunnel.name,
                client_id=stored.client_id,
            ) -> None:
                self.export_peer_client(
                    tunnel_name,
                    client_id,
                )

            return (
                rename_peer,
                show_qr,
                export_config,
                action_context,
            )

        # Aktualne WireGuard peers.
        for index, peer in enumerate(
            tunnel.peers,
            start=1,
        ):
            card_key = (
                tunnel.name,
                peer.public_key,
            )
            active_keys.add(card_key)

            stored = stored_clients.get(
                peer.public_key
            )

            edit_peer_callback = None
            copy_key_callback = None

            if stored is None:
                def edit_external(
                    *,
                    tunnel_name=tunnel.name,
                    public_key=peer.public_key,
                ) -> None:
                    self.edit_external_peer(
                        tunnel_name,
                        public_key,
                    )

                def copy_public_key(
                    *,
                    public_key=peer.public_key,
                ) -> None:
                    self.copy_peer_public_key(
                        public_key
                    )

                edit_peer_callback = edit_external
                copy_key_callback = copy_public_key

            device_name = (
                stored.display_name
                if stored is not None
                else None
            )

            (
                rename_callback,
                qr_callback,
                export_callback,
                action_context,
            ) = callbacks_for(stored)

            if stored is None:
                action_context = (
                    tunnel.name,
                    peer.public_key,
                    "external",
                    get_language(),
                    tunnel.active,
                )

            revoke_callback = None

            if stored is not None and tunnel.active:
                def revoke_peer(
                    *,
                    tunnel_name=tunnel.name,
                    public_key=stored.public_key,
                    display_name=stored.display_name,
                ) -> None:
                    self.revoke_peer_client(
                        tunnel_name,
                        public_key,
                        display_name,
                    )

                revoke_callback = revoke_peer

            card = self._peer_cards.get(
                card_key
            )

            if card is None:
                card = PeerCard(
                    peer,
                    number=index,
                    device_name=device_name,
                    tunnel_active=tunnel.active,
                    rename_callback=rename_callback,
                    qr_callback=qr_callback,
                    export_callback=export_callback,
                    revoke_callback=revoke_callback,
                    edit_peer_callback=edit_peer_callback,
                    copy_key_callback=copy_key_callback,
                )

                card._bla_action_context = (
                    action_context
                )

                self._peer_cards[
                    card_key
                ] = card

                self.peers_layout.insertWidget(
                    self.peers_layout.count() - 1,
                    card,
                )

            else:
                card.update_peer(
                    peer,
                    number=index,
                    device_name=device_name,
                    tunnel_active=tunnel.active,
                )

                if (
                    getattr(
                        card,
                        "_bla_action_context",
                        None,
                    )
                    != action_context
                ):
                    card.set_action_callbacks(
                        rename_callback=rename_callback,
                        qr_callback=qr_callback,
                        export_callback=export_callback,
                        revoke_callback=revoke_callback,
                        edit_peer_callback=edit_peer_callback,
                        copy_key_callback=copy_key_callback,
                    )

                    card._bla_action_context = (
                        action_context
                    )

        # StoredClient bez odpowiedniego Peer
        # oznacza cofnięty dostęp.
        revoked_clients = [
            client
            for client in stored_client_list
            if client.public_key
            not in live_public_keys
        ]

        for stored in revoked_clients:
            card_key = (
                tunnel.name,
                stored.public_key,
            )
            active_keys.add(card_key)

            (
                rename_callback,
                qr_callback,
                export_callback,
                action_context,
            ) = callbacks_for(stored)

            card = self._peer_cards.get(
                card_key
            )

            if card is None:
                card = PeerCard(
                    None,
                    device_name=stored.display_name,
                    rename_callback=rename_callback,
                    qr_callback=qr_callback,
                    export_callback=export_callback,
                )

                self._peer_cards[
                    card_key
                ] = card

                self.peers_layout.insertWidget(
                    self.peers_layout.count() - 1,
                    card,
                )

            card.update_revoked_client(
                display_name=stored.display_name,
                address=stored.address,
                public_key=stored.public_key,
            )

            if (
                getattr(
                    card,
                    "_bla_action_context",
                    None,
                )
                != action_context
            ):
                card.set_action_callbacks(
                    rename_callback=rename_callback,
                    qr_callback=qr_callback,
                    export_callback=export_callback,
                )

                card._bla_action_context = (
                    action_context
                )

        stale_keys = [
            key
            for key in self._peer_cards
            if key not in active_keys
        ]

        for key in stale_keys:
            card = self._peer_cards.pop(key)

            self.peers_layout.removeWidget(
                card
            )
            card.deleteLater()

    def clear_details(
        self: MainWindow,
    ) -> None:
        self.connection_status_dot_animation.stop()
        self.connection_status_dot.set_dot_size(10.0)
        self.connection_status_dot.set_color(
            "#778392"
        )

        self.connection_status.setText(
            tr("tunnel.disconnected")
            .removeprefix("○")
            .strip()
        )
        self.connection_status.setStyleSheet(
            "color: #778392;"
        )
        self.tunnel_name_label.setText(
            tr("tunnel.select")
        )
        self.status_description.setText(
            tr("tunnel.select_help")
        )

        self.address_card.set_value("—")
        self.handshake_card.set_value("—")
        self.rx_card.set_value("0 B")
        self.tx_card.set_value("0 B")

        self.action_button.setEnabled(False)
        self.edit_button.setEnabled(False)
        self.delete_button.setEnabled(False)
        self.add_device_button.setEnabled(False)

        self.peers_scroll.hide()
        self.empty_state.show()
        self.empty_state.setText(
            tr("peer.no_tunnel_selected")
        )
        self.peers_count_label.setText("")
