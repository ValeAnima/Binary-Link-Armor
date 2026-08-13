from __future__ import annotations

from typing import TYPE_CHECKING, Literal

from PySide6.QtWidgets import (
    QAbstractButton,
    QDialog,
    QMessageBox,
)

from wireguard_gui.backend.wireguard import (
    WireGuardError,
    read_tunnel_config,
    restart_tunnel,
    restore_tunnel_backup,
    write_tunnel_config,
)
from wireguard_gui.widgets.config_editor import (
    ConfigEditorDialog,
)
from wireguard_gui.widgets.peer_editor import (
    PeerEditorDialog,
)
from wireguard_gui.config import (
    parse_config,
    serialize_config,
)

from wireguard_gui.i18n import tr

if TYPE_CHECKING:
    from wireguard_gui.main_window import (
        MainWindow,
    )


SaveMode = Literal[
    "save",
    "restart",
    "cancel",
]


class MainWindowEditorMixin:
    def edit_external_peer(
        self: MainWindow,
        tunnel_name: str,
        public_key: str,
    ) -> None:
        tunnel = self.tunnels.get(
            tunnel_name
        )

        if tunnel is None:
            return

        self.refresh_timer.stop()

        try:
            original_text = read_tunnel_config(
                tunnel_name
            )

            config = parse_config(
                original_text,
                name=tunnel_name,
            )
        except Exception as exc:
            QMessageBox.critical(
                self,
                tr("peer_card.edit_peer"),
                str(exc),
            )
            self.refresh_timer.start(5000)
            return

        matches = [
            peer
            for peer in config.peers
            if peer.public_key.strip()
            == public_key.strip()
        ]

        if len(matches) != 1:
            QMessageBox.critical(
                self,
                tr("peer_card.edit_peer"),
                tr("peer_card.peer_not_found"),
            )
            self.refresh_timer.start(5000)
            return

        peer = matches[0]

        editor = PeerEditorDialog(
            peer,
            parent=self,
        )

        result = editor.exec()

        if (
            result
            != QDialog.DialogCode.Accepted
            or not editor.accepted_changes
        ):
            self.refresh_timer.start(5000)
            return

        new_content = serialize_config(
            config
        )

        if new_content == original_text:
            self.refresh_timer.start(5000)
            return

        save_mode: SaveMode = "save"

        if tunnel.active:
            save_mode = (
                self.ask_active_tunnel_save_mode(
                    tunnel_name
                )
            )

            if save_mode == "cancel":
                self.refresh_timer.start(5000)
                return

        try:
            payload = write_tunnel_config(
                tunnel_name,
                new_content,
            )
        except WireGuardError as exc:
            self.show_backend_error(exc)
            self.refresh_timer.start(5000)
            return

        backup_path = str(
            payload.get(
                "backup",
                "",
            )
        )

        if save_mode == "restart":
            self.restart_after_config_save(
                tunnel_name,
                backup_path,
            )
        else:
            self.show_config_saved_message(
                payload
            )

        self.refresh_timer.start(5000)
        self.refresh_tunnels()


    def edit_selected_tunnel(
        self: MainWindow,
    ) -> None:
        if self.selected_tunnel is None:
            return

        tunnel = self.tunnels.get(
            self.selected_tunnel
        )

        if tunnel is None:
            return

        self.set_tunnel_actions_enabled(
            False
        )
        self.refresh_timer.stop()

        try:
            config_text = (
                read_tunnel_config(
                    tunnel.name
                )
            )
        except WireGuardError as exc:
            self.show_backend_error(exc)
            self.finish_editor_operation()
            return

        editor = ConfigEditorDialog(
            tunnel.name,
            config_text,
            self,
        )

        result = editor.exec()

        if (
            result
            != QDialog.DialogCode.Accepted
            or editor.accepted_content
            is None
        ):
            self.finish_editor_operation()
            return

        new_content = (
            editor.accepted_content
        )

        if new_content == config_text:
            QMessageBox.information(
                self,
                tr("editor.no_changes_title"),
            tr("editor.no_changes_body"),
            )
            self.finish_editor_operation()
            return

        save_mode: SaveMode = "save"

        if tunnel.active:
            save_mode = (
                self.ask_active_tunnel_save_mode(
                    tunnel.name
                )
            )

            if save_mode == "cancel":
                self.finish_editor_operation()
                return

        try:
            payload = (
                write_tunnel_config(
                    tunnel.name,
                    new_content,
                )
            )
        except WireGuardError as exc:
            self.show_backend_error(exc)
            self.finish_editor_operation()
            return

        backup_path = str(
            payload.get(
                "backup",
                "",
            )
        )

        if save_mode == "restart":
            self.restart_after_config_save(
                tunnel.name,
                backup_path,
            )
        else:
            self.show_config_saved_message(
                payload
            )

        self.finish_editor_operation(
            refresh=True
        )

    def ask_active_tunnel_save_mode(
        self: MainWindow,
        tunnel_name: str,
    ) -> SaveMode:
        box = QMessageBox(self)

        box.setWindowTitle(
            tr("editor.active_title")
        )
        box.setIcon(
            QMessageBox.Icon.Question
        )

        box.setText(
            tr(
                "editor.active_text",
                tunnel=tunnel_name,
            )
        )

        box.setInformativeText(
            tr("editor.active_info")
        )

        save_only_button = box.addButton(
            tr("editor.save_only"),
            QMessageBox.ButtonRole.AcceptRole,
        )

        restart_button = box.addButton(
            tr("editor.save_restart"),
            QMessageBox.ButtonRole.ActionRole,
        )

        cancel_button = box.addButton(
            tr("editor.cancel"),
            QMessageBox.ButtonRole.RejectRole,
        )

        box.setDefaultButton(
            restart_button
        )

        box.exec()

        clicked = box.clickedButton()

        if clicked is restart_button:
            return "restart"

        if clicked is save_only_button:
            return "save"

        if clicked is cancel_button:
            return "cancel"

        return "cancel"

    def restart_after_config_save(
        self: MainWindow,
        tunnel_name: str,
        backup_path: str,
    ) -> None:
        try:
            restart_tunnel(
                tunnel_name
            )
        except WireGuardError as exc:
            self.handle_restart_failure(
                tunnel_name,
                backup_path,
                exc,
            )
            return

        message = tr(
        "editor.restart_success_body"
    )

        if backup_path:
            message += tr(
            "editor.previous_backup",
            path=backup_path,
        )

        QMessageBox.information(
            self,
            tr("editor.restart_success_title"),
            message,
        )

    def handle_restart_failure(
        self: MainWindow,
        tunnel_name: str,
        backup_path: str,
        error: Exception,
    ) -> None:
        box = QMessageBox(self)

        box.setWindowTitle(
            tr("editor.restart_failed_title")
        )
        box.setIcon(
            QMessageBox.Icon.Critical
        )

        box.setText(
            tr("editor.restart_failed_body")
        )

        box.setInformativeText(
            str(error)
        )

        restore_button: (
            QAbstractButton | None
        ) = None

        if backup_path:
            restore_button = box.addButton(
                tr("editor.restore_previous"),
                QMessageBox.ButtonRole.ActionRole,
            )

        close_button = box.addButton(
            tr("editor.close"),
            QMessageBox.ButtonRole.RejectRole,
        )

        box.setDefaultButton(
            close_button
        )

        box.exec()

        if (
            restore_button is not None
            and box.clickedButton()
            is restore_button
        ):
            self.restore_previous_config(
                tunnel_name,
                backup_path,
            )

    def restore_previous_config(
        self: MainWindow,
        tunnel_name: str,
        backup_path: str,
    ) -> None:
        try:
            payload = (
                restore_tunnel_backup(
                    tunnel_name,
                    backup_path,
                )
            )
        except WireGuardError as exc:
            QMessageBox.critical(
                self,
                tr("editor.restore_failed_title"),
                str(exc),
            )
            return

        recovery_backup = str(
            payload.get(
                "recovery_backup",
                "",
            )
        )

        message = tr(
        "editor.restored_body"
    )

        if recovery_backup:
            message += tr(
            "editor.recovery_backup",
            path=recovery_backup,
        )

        restart_choice = (
            QMessageBox.question(
                self,
                tr("editor.restored_title"),
                (
                    message
                    + tr("editor.retry_restart")
                ),
                (
                    QMessageBox.StandardButton.Yes
                    | QMessageBox.StandardButton.No
                ),
                QMessageBox.StandardButton.Yes,
            )
        )

        if (
            restart_choice
            != QMessageBox.StandardButton.Yes
        ):
            return

        try:
            restart_tunnel(
                tunnel_name
            )
        except WireGuardError as exc:
            QMessageBox.critical(
                self,
                tr("editor.still_down_title"),
                tr(
                    "editor.still_down_body",
                    error=str(exc),
                ),
            )
            return

        QMessageBox.information(
            self,
            tr("editor.restored_title"),
            tr(
                "editor.restored_restarted_body"
            ),
        )

    def show_config_saved_message(
        self: MainWindow,
        payload: dict,
    ) -> None:
        backup_path = str(
            payload.get(
                "backup",
                "",
            )
        )

        restart_required = bool(
            payload.get(
                "restart_required",
                False,
            )
        )

        message = tr(
        "editor.saved_body"
    )

        if backup_path:
            message += tr(
            "editor.backup_created",
            path=backup_path,
        )

        if restart_required:
            message += tr(
            "editor.restart_pending"
        )

        QMessageBox.information(
            self,
            tr("editor.saved_title"),
            message,
        )

    def finish_editor_operation(
        self: MainWindow,
        *,
        refresh: bool = False,
    ) -> None:
        self.refresh_timer.start(
            5000
        )

        if refresh:
            self.refresh_tunnels()
            return

        if (
            self.selected_tunnel
            in self.tunnels
        ):
            self.set_tunnel_actions_enabled(
                True
            )
