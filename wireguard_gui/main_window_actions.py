from __future__ import annotations
from pathlib import Path

from wireguard_gui.i18n import tr
from wireguard_gui.errors import AppError
from wireguard_gui.config import (
    ConfigParseError,
    ValidationSeverity,
    parse_config,
    validate_config,
)

import re

from typing import TYPE_CHECKING

from PySide6.QtWidgets import QApplication, QDialog, QFileDialog, QInputDialog, QMessageBox

from wireguard_gui.backend.wireguard import (
    WireGuardError,
    connect_tunnel,
    create_tunnel_config,
    delete_tunnel_config,
    disconnect_tunnel,
    generate_private_key,
)

from wireguard_gui.widgets.tunnel_wizard import (
    TunnelWizardDialog,
)
from wireguard_gui.widgets.device_provision_dialog import (
    DeviceProvisionDialog,
)
from wireguard_gui.widgets.qr_dialog import (
    QrConfigDialog,
)
from wireguard_gui.provisioning import (
    provision_and_save_client,
    revoke_client_access,
)
from wireguard_gui.client_store import (
    load_client_config,
    rename_client,
)

if TYPE_CHECKING:
    from wireguard_gui.main_window import MainWindow


class MainWindowActionsMixin:
    def create_new_tunnel(
        self: MainWindow,
    ) -> None:
        name_dialog = QInputDialog(self)
        name_dialog.setWindowTitle(tr("add_tunnel.title"))
        name_dialog.setLabelText(
            tr("add_tunnel.prompt")
        )
        name_dialog.setOkButtonText(
            tr("add_tunnel.ok")
        )
        name_dialog.setCancelButtonText(
            tr("add_tunnel.cancel")
        )
        name_dialog.setInputMode(
            QInputDialog.InputMode.TextInput
        )

        name_dialog.setStyleSheet(
            """
            QInputDialog {
                background: #f5f5f7;
                color: #1d1d1f;
                font-family: "Poppins", "Noto Sans", sans-serif;
                font-size: 14px;
            }

            QLabel {
                color: #1d1d1f;
                background: transparent;
            }

            QLineEdit {
                min-height: 38px;
                color: #1d1d1f;
                background: #ffffff;
                border: 1px solid #d2d2d7;
                border-radius: 9px;
                padding: 0 10px;
                selection-background-color: #b9d9ff;
            }

            QLineEdit:focus {
                border: 1px solid #0071e3;
            }

            QPushButton {
                min-height: 36px;
                border-radius: 9px;
                padding: 0 16px;
                font-weight: 700;
                color: #1d1d1f;
                background: #f2f2f7;
                border: 1px solid #d2d2d7;
            }

            QPushButton:hover {
                background: #e9e9ee;
            }
            """
        )

        if (
            name_dialog.exec()
            != QDialog.DialogCode.Accepted
        ):
            return

        name = name_dialog.textValue().strip()

        if not name:
            QMessageBox.warning(
                self,
                tr("add_tunnel.title"),
                tr("actions.name_empty"),
            )
            return

        if not re.fullmatch(
            r"[A-Za-z0-9_.-]{1,15}",
            name,
        ):
            QMessageBox.warning(
                self,
                tr("add_tunnel.title"),
                tr("actions.name_invalid"),
            )
            return

        if name in self.tunnels:
            QMessageBox.warning(
                self,
                tr("add_tunnel.title"),
                tr("actions.name_exists", name=name),
            )
            return

        try:
            private_key = generate_private_key()
        except WireGuardError as exc:
            self.show_backend_error(exc)
            return

        wizard = TunnelWizardDialog(
            name,
            private_key,
            self,
        )

        result = wizard.exec()

        if (
            result != QDialog.DialogCode.Accepted
            or wizard.generated_config is None
        ):
            return

        try:
            create_tunnel_config(
                name,
                wizard.generated_config,
            )
        except WireGuardError as exc:
            self.show_backend_error(exc)
            return

        self.selected_tunnel = name
        self.refresh_tunnels()

        QMessageBox.information(
            self,
            tr("actions.created_title"),
            tr("actions.created_body", name=name),
        )

    def import_tunnel_config(
        self: MainWindow,
    ) -> None:
        file_name, _ = QFileDialog.getOpenFileName(
            self,
            tr("import_tunnel.title"),
            "",
            tr("import_tunnel.filter"),
        )

        if not file_name:
            return

        source_path = Path(file_name)
        name = source_path.stem

        if not re.fullmatch(
            r"[A-Za-z0-9_.-]{1,15}",
            name,
        ):
            QMessageBox.warning(
                self,
                tr("import_tunnel.title"),
                tr(
                    "import_tunnel.name_invalid",
                    name=name,
                ),
            )
            return

        if name in self.tunnels:
            QMessageBox.warning(
                self,
                tr("import_tunnel.title"),
                tr(
                    "actions.name_exists",
                    name=name,
                ),
            )
            return

        try:
            content = source_path.read_text(
                encoding="utf-8"
            )
        except UnicodeDecodeError:
            QMessageBox.critical(
                self,
                tr("import_tunnel.title"),
                tr("import_tunnel.utf8_error"),
            )
            return
        except OSError as exc:
            QMessageBox.critical(
                self,
                tr("import_tunnel.title"),
                tr(
                    "import_tunnel.read_error",
                    error=str(exc),
                ),
            )
            return

        try:
            config = parse_config(
                content,
                name=name,
            )
        except ConfigParseError as exc:
            message = tr(
                exc.message_key,
                **exc.message_params,
            )

            if exc.line_number is not None:
                message = tr(
                    "parser.line_error",
                    line=exc.line_number,
                    message=message,
                )

            QMessageBox.critical(
                self,
                tr("import_tunnel.invalid_title"),
                message,
            )
            return

        issues = validate_config(config)

        errors = [
            issue
            for issue in issues
            if (
                issue.severity
                is ValidationSeverity.ERROR
            )
        ]

        warnings = [
            issue
            for issue in issues
            if (
                issue.severity
                is ValidationSeverity.WARNING
            )
        ]

        if errors:
            first_error = errors[0]

            message = tr(
                first_error.message_key,
                **first_error.message_params,
            )

            if len(errors) > 1:
                message += tr(
                    "config_editor.more",
                    count=len(errors) - 1,
                )

            QMessageBox.critical(
                self,
                tr("import_tunnel.invalid_title"),
                message,
            )
            return

        if warnings:
            first_warning = warnings[0]

            message = tr(
                first_warning.message_key,
                **first_warning.message_params,
            )

            if len(warnings) > 1:
                message += tr(
                    "config_editor.more",
                    count=len(warnings) - 1,
                )

            answer = QMessageBox.question(
                self,
                tr("import_tunnel.warning_title"),
                tr(
                    "import_tunnel.warning_body",
                    message=message,
                ),
                QMessageBox.StandardButton.Yes
                | QMessageBox.StandardButton.No,
                QMessageBox.StandardButton.No,
            )

            if (
                answer
                != QMessageBox.StandardButton.Yes
            ):
                return

        try:
            create_tunnel_config(
                name,
                content,
            )
        except WireGuardError as exc:
            self.show_backend_error(exc)
            return

        self.selected_tunnel = name
        self.refresh_tunnels()

        QMessageBox.information(
            self,
            tr("import_tunnel.success_title"),
            tr(
                "import_tunnel.success_body",
                name=name,
            ),
        )

    def add_device_to_selected_tunnel(
        self: MainWindow,
    ) -> None:
        if self.selected_tunnel is None:
            return

        tunnel = self.tunnels.get(
            self.selected_tunnel
        )

        if tunnel is None:
            return

        dialog = DeviceProvisionDialog(
            tunnel.name,
            self,
        )

        if (
            dialog.exec()
            != QDialog.DialogCode.Accepted
        ):
            return

        try:
            result = provision_and_save_client(
                tunnel_name=tunnel.name,
                display_name=dialog.display_name,
                client_address=dialog.client_address,
                endpoint=dialog.endpoint,
                client_allowed_ips=(
                    dialog.client_allowed_ips
                ),
                dns_servers=dialog.dns_servers,
                persistent_keepalive=(
                    dialog.persistent_keepalive
                ),
            )
        except Exception as exc:
            QMessageBox.critical(
                self,
                tr("actions.device_add_failed_title"),
                str(exc),
            )
            return

        self.refresh_tunnels()

        qr = QrConfigDialog(
            result.client_config,
            f"{dialog.display_name} — WireGuard",
            self,
        )
        qr.exec()
    def rename_peer_client(
        self: MainWindow,
        tunnel_name: str,
        client_id: str,
        current_name: str,
    ) -> None:
        dialog = QInputDialog(self)
        dialog.setWindowTitle(
            tr("peer_card.rename")
        )
        dialog.setLabelText(
            tr("peer_card.rename_prompt")
        )
        dialog.setTextValue(
            current_name
        )
        dialog.setOkButtonText(
            tr("peer_card.rename")
        )

        if (
            dialog.exec()
            != QDialog.DialogCode.Accepted
        ):
            return

        new_name = dialog.textValue().strip()

        if (
            not new_name
            or new_name == current_name
        ):
            return

        try:
            rename_client(
                tunnel_name,
                client_id,
                new_name,
            )
        except Exception as exc:
            QMessageBox.critical(
                self,
                tr("peer_card.rename"),
                str(exc),
            )
            return

        self.refresh_tunnels()

    def revoke_peer_client(
        self: MainWindow,
        tunnel_name: str,
        public_key: str,
        display_name: str,
    ) -> None:
        answer = QMessageBox.question(
            self,
            tr("peer_card.revoke"),
            tr(
                "peer_card.revoke_confirm",
                name=display_name,
            ),
            QMessageBox.StandardButton.Yes
            | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No,
        )

        if answer != QMessageBox.StandardButton.Yes:
            return

        try:
            revoke_client_access(
                tunnel_name=tunnel_name,
                public_key=public_key,
            )
        except Exception as exc:
            # Zapis konfiguracji i restart to dwa osobne
            # etapy. Po błędzie odświeżamy UI, żeby
            # pokazać rzeczywisty stan tunelu.
            self.refresh_tunnels()

            QMessageBox.critical(
                self,
                tr("peer_card.revoke"),
                str(exc),
            )
            return

        self.refresh_tunnels()


    def copy_peer_public_key(
        self: MainWindow,
        public_key: str,
    ) -> None:
        QApplication.clipboard().setText(
            public_key
        )


    def export_peer_client(
        self: MainWindow,
        tunnel_name: str,
        client_id: str,
    ) -> None:
        try:
            config_text = load_client_config(
                tunnel_name,
                client_id,
            )
        except Exception as exc:
            QMessageBox.critical(
                self,
                tr("peer_card.export"),
                str(exc),
            )
            return

        file_name, _ = QFileDialog.getSaveFileName(
            self,
            tr("peer_card.export"),
            f"{client_id}.conf",
            "WireGuard (*.conf);;All files (*)",
        )

        if not file_name:
            return

        destination = Path(file_name)

        if destination.suffix.lower() != ".conf":
            destination = destination.with_suffix(
                destination.suffix + ".conf"
                if destination.suffix
                else ".conf"
            )

        try:
            destination.write_text(
                config_text,
                encoding="utf-8",
            )
            destination.chmod(0o600)
        except Exception as exc:
            QMessageBox.critical(
                self,
                tr("peer_card.export"),
                str(exc),
            )

    def delete_selected_tunnel(
        self: MainWindow,
    ) -> None:
        if self.selected_tunnel is None:
            return

        tunnel = self.tunnels.get(
            self.selected_tunnel
        )

        if tunnel is None:
            return

        if tunnel.active:
            QMessageBox.warning(
                self,
                tr("actions.delete_title"),
                tr("actions.delete_active_body"),
            )
            return

        answer = QMessageBox.question(
            self,
            tr("actions.delete_title"),
            tr(
                "actions.delete_confirm_body",
                tunnel=tunnel.name,
            ),
            QMessageBox.StandardButton.Yes
            | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No,
        )

        if answer != QMessageBox.StandardButton.Yes:
            return

        try:
            delete_tunnel_config(
                tunnel.name
            )
        except WireGuardError as exc:
            self.show_backend_error(exc)
            return

        self.selected_tunnel = None
        self.refresh_tunnels()

        QMessageBox.information(
            self,
            tr("actions.deleted_title"),
            tr(
                "actions.deleted_body",
                tunnel=tunnel.name,
            ),
        )

    def set_tunnel_actions_enabled(
        self: MainWindow,
        enabled: bool,
    ) -> None:
        self.action_button.setEnabled(enabled)
        self.edit_button.setEnabled(enabled)
        self.delete_button.setEnabled(enabled)
        self.add_device_button.setEnabled(enabled)

    def toggle_selected_tunnel(
        self: MainWindow,
    ) -> None:
        if self.selected_tunnel is None:
            return

        tunnel = self.tunnels.get(
            self.selected_tunnel
        )

        if tunnel is None:
            return

        self.set_tunnel_actions_enabled(False)
        self.refresh_timer.stop()

        try:
            if tunnel.active:
                disconnect_tunnel(
                    tunnel.name
                )
            else:
                connect_tunnel(
                    tunnel.name
                )
        except WireGuardError as exc:
            self.show_backend_error(exc)
        finally:
            self.refresh_timer.start(5000)
            self.refresh_tunnels()

    def show_backend_error(
        self: MainWindow,
        error: Exception,
    ) -> None:
        if isinstance(error, AppError):
            message = tr(
                error.message_key,
                **error.message_params,
            )

            if error.detail:
                message = tr(
                    "error.with_detail",
                    message=message,
                    detail=error.detail,
                )
        else:
            message = str(error)

        QMessageBox.critical(
            self,
            "Binary Link Armor",
            message,
        )
