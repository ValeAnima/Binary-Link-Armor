from __future__ import annotations

from PySide6.QtWidgets import (
    QDialog,
    QDialogButtonBox,
    QFormLayout,
    QLabel,
    QLineEdit,
    QVBoxLayout,
    QWidget,
)

from wireguard_gui.config import PeerConfig
from wireguard_gui.i18n import tr


class PeerEditorDialog(QDialog):
    def __init__(
        self,
        peer: PeerConfig,
        *,
        parent: QWidget | None = None,
    ) -> None:
        super().__init__(parent)

        self.peer = peer
        self._accepted = False

        self.setWindowTitle(
            tr("peer_card.edit_peer")
        )
        self.setModal(True)
        self.resize(620, 360)

        self.apply_style()

        layout = QVBoxLayout(self)
        layout.setContentsMargins(22, 20, 22, 20)
        layout.setSpacing(16)

        description = QLabel(
            tr("peer_card.edit_peer_description")
        )
        description.setWordWrap(True)
        layout.addWidget(description)

        form = QFormLayout()
        form.setHorizontalSpacing(18)
        form.setVerticalSpacing(12)

        self.public_key_edit = QLineEdit(
            peer.public_key
        )
        self.preshared_key_edit = QLineEdit(
            peer.preshared_key
        )
        self.endpoint_edit = QLineEdit(
            peer.endpoint
        )
        self.allowed_ips_edit = QLineEdit(
            ", ".join(peer.allowed_ips)
        )
        self.keepalive_edit = QLineEdit(
            str(peer.persistent_keepalive)
            if peer.persistent_keepalive is not None
            else ""
        )

        form.addRow(
            "PublicKey",
            self.public_key_edit,
        )
        form.addRow(
            "PresharedKey",
            self.preshared_key_edit,
        )
        form.addRow(
            "Endpoint",
            self.endpoint_edit,
        )
        form.addRow(
            "AllowedIPs",
            self.allowed_ips_edit,
        )
        form.addRow(
            "PersistentKeepalive",
            self.keepalive_edit,
        )

        layout.addLayout(form)

        self.buttons = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Save
            | QDialogButtonBox.StandardButton.Cancel
        )

        self.buttons.accepted.connect(
            self.accept_changes
        )
        self.buttons.rejected.connect(
            self.reject
        )

        layout.addWidget(self.buttons)

    def apply_style(self) -> None:
        self.setStyleSheet(
            """
            QDialog {
                background: #f5f5f7;
                color: #1d1d1f;
                font-family: "Poppins", "Noto Sans", sans-serif;
                font-size: 14px;
            }

            QLabel {
                color: #3a3a3c;
                background: transparent;
            }

            QLineEdit {
                background: #ffffff;
                color: #1d1d1f;
                border: 1px solid #d2d2d7;
                border-radius: 8px;
                padding: 8px 10px;
                min-height: 22px;
                selection-background-color: #0071e3;
                selection-color: #ffffff;
            }

            QLineEdit:focus {
                border: 1px solid #0071e3;
            }

            QPushButton {
                background: #ffffff;
                color: #1d1d1f;
                border: 1px solid #d2d2d7;
                border-radius: 8px;
                padding: 8px 18px;
                min-width: 90px;
            }

            QPushButton:hover {
                background: #e8e8ed;
            }

            QPushButton:default {
                background: #0071e3;
                color: #ffffff;
                border: 1px solid #0071e3;
            }

            QPushButton:default:hover {
                background: #0077ed;
            }
            """
        )


    @property
    def accepted_changes(self) -> bool:
        return self._accepted

    def accept_changes(self) -> None:
        public_key = (
            self.public_key_edit.text().strip()
        )

        if not public_key:
            self.public_key_edit.setFocus()
            return

        allowed_ips = [
            item.strip()
            for item
            in self.allowed_ips_edit.text().split(",")
            if item.strip()
        ]

        keepalive_text = (
            self.keepalive_edit.text().strip()
        )

        if keepalive_text:
            try:
                keepalive = int(keepalive_text)
            except ValueError:
                self.keepalive_edit.setFocus()
                return

            if keepalive < 0:
                self.keepalive_edit.setFocus()
                return
        else:
            keepalive = None

        self.peer.public_key = public_key
        self.peer.preshared_key = (
            self.preshared_key_edit.text().strip()
        )
        self.peer.endpoint = (
            self.endpoint_edit.text().strip()
        )
        self.peer.allowed_ips = allowed_ips
        self.peer.persistent_keepalive = keepalive

        self._accepted = True
        self.accept()
