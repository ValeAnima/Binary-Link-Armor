from __future__ import annotations

import time

from PySide6.QtCore import (
    Property,
    QEasingCurve,
    QPropertyAnimation,
    QRectF,
    Qt,
)
from PySide6.QtGui import QColor, QPainter

from PySide6.QtWidgets import (
    QFrame,
    QGridLayout,
    QHBoxLayout,
    QLabel,
    QMenu,
    QPushButton,
    QToolButton,
    QVBoxLayout,
    QWidget,
)

from wireguard_gui.backend.models import Peer
from wireguard_gui.i18n import tr



class PulsingDot(QWidget):
    def __init__(
        self,
        parent: QWidget | None = None,
    ) -> None:
        super().__init__(parent)

        self.setFixedSize(14, 14)

        self._dot_size = 10.0
        self._color = QColor("#30b566")

    def get_dot_size(self) -> float:
        return self._dot_size

    def set_dot_size(
        self,
        value: float,
    ) -> None:
        self._dot_size = float(value)
        self.update()

    dotSize = Property(
        float,
        get_dot_size,
        set_dot_size,
    )

    def set_color(
        self,
        color: str,
    ) -> None:
        self._color = QColor(color)
        self.update()

    def paintEvent(self, event) -> None:
        painter = QPainter(self)
        painter.setRenderHint(
            QPainter.RenderHint.Antialiasing,
            True,
        )
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(self._color)

        size = self._dot_size
        x = (self.width() - size) / 2.0
        y = (self.height() - size) / 2.0

        painter.drawEllipse(
            QRectF(
                x,
                y,
                size,
                size,
            )
        )


def format_bytes(value: int) -> str:
    units = ["B", "KB", "MB", "GB", "TB"]
    number = float(value)

    for unit in units:
        if number < 1024 or unit == units[-1]:
            if unit == "B":
                return f"{int(number)} {unit}"

            return f"{number:.1f} {unit}"

        number /= 1024

    return f"{value} B"


def format_handshake(timestamp: int) -> str:
    if timestamp <= 0:
        return tr("peer_card.no_handshake")

    seconds = max(0, int(time.time()) - timestamp)

    if seconds < 60:
        return tr("peer_card.seconds_ago", count=seconds)

    minutes = seconds // 60

    if minutes < 60:
        return tr("peer_card.minutes_ago", count=minutes)

    hours = minutes // 60

    if hours < 24:
        return tr("peer_card.hours_ago", count=hours)

    return tr("peer_card.days_ago", count=hours // 24)


def shorten_key(key: str) -> str:
    if len(key) <= 30:
        return key

    return f"{key[:16]}…{key[-10:]}"


class PeerCard(QFrame):
    def __init__(
        self,
        peer: Peer | None,
        *,
        number: int = 1,
        device_name: str | None = None,
        tunnel_active: bool = True,
        rename_callback=None,
        qr_callback=None,
        export_callback=None,
        revoke_callback=None,
        edit_peer_callback=None,
        copy_key_callback=None,
        parent=None,
    ) -> None:
        super().__init__(parent)

        self.setObjectName("peerCard")
        self.setMinimumHeight(180)

        self.rename_callback = rename_callback
        self.qr_callback = qr_callback
        self.export_callback = export_callback
        self.revoke_callback = revoke_callback
        self.edit_peer_callback = edit_peer_callback
        self.copy_key_callback = copy_key_callback

        self.build_ui()

        if peer is not None:
            self.update_peer(
                peer,
                number=number,
                device_name=device_name,
                tunnel_active=tunnel_active,
            )

        self.setStyleSheet(
            """
            QFrame#peerCard {
                background: #f9f9fb;
                border: 1px solid #dedee3;
                border-radius: 13px;
            }

            QLabel {
                background: transparent;
            }

            QLabel#peerTitle {
                color: #1d1d1f;
                font-size: 16px;
                font-weight: 700;
            }

            QLabel#peerStatus {
                font-size: 12px;
                font-weight: 700;
            }

            QLabel#fieldLabel {
                color: #86868b;
                font-size: 11px;
                font-weight: 700;
            }

            QLabel#fieldValue {
                color: #3a3a3c;
                font-size: 13px;
            }

            QLabel#transferValue {
                color: #1d1d1f;
                font-size: 14px;
                font-weight: 650;
            }

            QToolButton#peerActionsButton {
                min-height: 28px;
                color: #0071e3;
                background: #ffffff;
                border: 1px solid #d2d2d7;
                border-radius: 8px;
                padding: 0 12px;
                font-size: 12px;
                font-weight: 700;
            }

            QToolButton#peerActionsButton:hover {
                background: #f2f7ff;
                border-color: #b8cce5;
            }

            QToolButton#peerActionsButton:pressed {
                background: #e5f0ff;
            }

            QToolButton#peerActionsButton {
                min-height: 28px;
                color: #0071e3;
                background: #ffffff;
                border: 1px solid #d2d2d7;
                border-radius: 8px;
                padding: 0 12px;
                font-size: 12px;
                font-weight: 700;
            }

            QToolButton#peerActionsButton:hover {
                background: #f2f7ff;
                border-color: #b8cce5;
            }

            QToolButton#peerActionsButton:pressed {
                background: #e5f0ff;
            }
            """
        )

    def build_ui(self) -> None:
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(18, 16, 18, 16)
        main_layout.setSpacing(14)

        header_layout = QHBoxLayout()

        self.title_label = QLabel()
        self.title_label.setObjectName("peerTitle")

        self.status_dot = PulsingDot()

        self.status_dot_animation = QPropertyAnimation(
            self.status_dot,
            b"dotSize",
            self,
        )
        self.status_dot_animation.setDuration(2600)
        self.status_dot_animation.setStartValue(10.0)
        self.status_dot_animation.setKeyValueAt(
            0.5,
            5.5,
        )
        self.status_dot_animation.setEndValue(10.0)
        self.status_dot_animation.setEasingCurve(
            QEasingCurve.Type.InOutSine
        )
        self.status_dot_animation.setLoopCount(-1)

        self.status_label = QLabel()
        self.status_label.setObjectName("peerStatus")

        self.peer_actions_button = QToolButton()
        self.peer_actions_button.setText("⋮")
        self.peer_actions_button.setObjectName("peerActionsButton")
        self.peer_actions_button.setFixedSize(36, 28)

        self.peer_actions_menu = QMenu(self.peer_actions_button)

        self.peer_actions_menu.setStyleSheet(
            """
            QMenu {
                background: #ffffff;
                color: #1d1d1f;
                border: 1px solid #d2d2d7;
                border-radius: 10px;
                padding: 6px;
                font-size: 13px;
            }

            QMenu::item {
                background: transparent;
                padding: 8px 28px 8px 12px;
                border-radius: 6px;
            }

            QMenu::item:selected {
                background: #f2f7ff;
                color: #0071e3;
            }

            QMenu::separator {
                height: 1px;
                background: #e5e5ea;
                margin: 6px 8px;
            }
            """
        )

        if self.edit_peer_callback is not None:
            edit_peer_action = (
                self.peer_actions_menu.addAction(
                    tr("peer_card.edit_peer")
                )
            )
            edit_peer_action.triggered.connect(
                self.edit_peer_callback
            )

        if self.copy_key_callback is not None:
            copy_key_action = (
                self.peer_actions_menu.addAction(
                    tr("peer_card.copy_public_key")
                )
            )
            copy_key_action.triggered.connect(
                self.copy_key_callback
            )

        if self.rename_callback is not None:
            rename_action = self.peer_actions_menu.addAction(
                tr("peer_card.rename")
            )
            rename_action.triggered.connect(
                self.rename_callback
            )

        if self.qr_callback is not None:
            qr_action = self.peer_actions_menu.addAction(
                tr("peer_card.show_qr")
            )
            qr_action.triggered.connect(
                self.qr_callback
            )

        if self.export_callback is not None:
            export_action = self.peer_actions_menu.addAction(
                tr("peer_card.export")
            )
            export_action.triggered.connect(
                self.export_callback
            )

        if self.revoke_callback is not None:
            self.peer_actions_menu.addSeparator()

            revoke_action = self.peer_actions_menu.addAction(
                tr("peer_card.revoke")
            )
            revoke_action.triggered.connect(
                self.revoke_callback
            )

        self.peer_actions_button.setVisible(
            not self.peer_actions_menu.isEmpty()
        )
        self.peer_actions_button.setMenu(
            self.peer_actions_menu
        )

        self.peer_actions_button.setPopupMode(
            QToolButton.ToolButtonPopupMode.InstantPopup
        )

        header_layout.addWidget(self.title_label)
        header_layout.addStretch()
        header_layout.addWidget(self.peer_actions_button)
        header_layout.addWidget(
            self.status_dot
        )
        header_layout.addWidget(self.status_label)

        fields_layout = QGridLayout()
        fields_layout.setHorizontalSpacing(26)
        fields_layout.setVerticalSpacing(10)
        fields_layout.setColumnStretch(1, 1)

        self._field_labels: dict[str, QLabel] = {}

        self.endpoint_value = self.create_field(
            fields_layout,
            0,
            "peer_card.endpoint",
        )
        self.allowed_ips_value = self.create_field(
            fields_layout,
            1,
            "peer_card.allowed_ips",
        )
        self.public_key_value = self.create_field(
            fields_layout,
            2,
            "peer_card.public_key",
        )
        self.handshake_value = self.create_field(
            fields_layout,
            3,
            "peer_card.handshake",
        )

        transfer_layout = QHBoxLayout()
        transfer_layout.setSpacing(24)

        self.rx_label = QLabel()
        self.rx_label.setObjectName("transferValue")

        self.tx_label = QLabel()
        self.tx_label.setObjectName("transferValue")

        transfer_layout.addWidget(self.rx_label)
        transfer_layout.addWidget(self.tx_label)
        transfer_layout.addStretch()

        main_layout.addLayout(header_layout)
        main_layout.addLayout(fields_layout)
        main_layout.addLayout(transfer_layout)

    def create_field(
        self,
        layout: QGridLayout,
        row: int,
        title_key: str,
    ) -> QLabel:
        title_label = QLabel(tr(title_key))
        title_label.setObjectName("fieldLabel")

        self._field_labels[title_key] = title_label

        value_label = QLabel("—")
        value_label.setObjectName("fieldValue")
        value_label.setWordWrap(True)
        value_label.setTextInteractionFlags(
            Qt.TextInteractionFlag.TextSelectableByMouse
        )

        layout.addWidget(title_label, row, 0)
        layout.addWidget(value_label, row, 1)

        return value_label

    def retranslate(self) -> None:
        for key, label in self._field_labels.items():
            label.setText(tr(key))

    def set_action_callbacks(
        self,
        *,
        rename_callback=None,
        qr_callback=None,
        export_callback=None,
        revoke_callback=None,
        edit_peer_callback=None,
        copy_key_callback=None,
    ) -> None:
        self.rename_callback = rename_callback
        self.qr_callback = qr_callback
        self.export_callback = export_callback
        self.revoke_callback = revoke_callback
        self.edit_peer_callback = edit_peer_callback
        self.copy_key_callback = copy_key_callback

        self.peer_actions_menu.clear()

        if self.edit_peer_callback is not None:
            edit_peer_action = (
                self.peer_actions_menu.addAction(
                    tr("peer_card.edit_peer")
                )
            )
            edit_peer_action.triggered.connect(
                self.edit_peer_callback
            )

        if self.copy_key_callback is not None:
            copy_key_action = (
                self.peer_actions_menu.addAction(
                    tr("peer_card.copy_public_key")
                )
            )
            copy_key_action.triggered.connect(
                self.copy_key_callback
            )

        if self.rename_callback is not None:
            rename_action = self.peer_actions_menu.addAction(
                tr("peer_card.rename")
            )
            rename_action.triggered.connect(
                self.rename_callback
            )

        if self.qr_callback is not None:
            qr_action = self.peer_actions_menu.addAction(
                tr("peer_card.show_qr")
            )
            qr_action.triggered.connect(
                self.qr_callback
            )

        if self.export_callback is not None:
            export_action = self.peer_actions_menu.addAction(
                tr("peer_card.export")
            )
            export_action.triggered.connect(
                self.export_callback
            )

        if self.revoke_callback is not None:
            self.peer_actions_menu.addSeparator()

            revoke_action = self.peer_actions_menu.addAction(
                tr("peer_card.revoke")
            )
            revoke_action.triggered.connect(
                self.revoke_callback
            )

        self.peer_actions_button.setVisible(
            not self.peer_actions_menu.isEmpty()
        )

    def update_revoked_client(
        self,
        *,
        display_name: str,
        address: str,
        public_key: str,
    ) -> None:
        self.title_label.setText(display_name)

        self.status_dot_animation.stop()
        self.status_dot.set_dot_size(10.0)
        self.status_dot.set_color("#d14343")

        self.status_label.setText(
            tr("peer_card.revoked")
        )
        self.status_label.setStyleSheet(
            "color: #d14343; background: transparent;"
        )

        self.endpoint_value.setText("—")
        self.allowed_ips_value.setText(
            address or "—"
        )

        self.public_key_value.setText(
            shorten_key(public_key)
        )
        self.public_key_value.setToolTip(
            public_key
        )

        self.handshake_value.setText("—")

        self.rx_label.setText(
            f"↓  {tr('peer_card.rx')}  0 B"
        )
        self.tx_label.setText(
            f"↑  {tr('peer_card.tx')}  0 B"
        )

    def update_peer(
        self,
        peer: Peer,
        *,
        number: int = 1,
        device_name: str | None = None,
        tunnel_active: bool = True,
    ) -> None:
        self.title_label.setText(
            device_name or f"Peer {number}"
        )

        age = (
            max(
                0,
                int(time.time())
                - peer.latest_handshake,
            )
            if peer.latest_handshake > 0
            else None
        )

        if not tunnel_active:
            self.status_dot_animation.stop()
            self.status_dot.set_dot_size(10.0)
            self.status_dot.set_color("#8e8e93")

            self.status_label.setText(
                tr("peer_card.tunnel_disconnected")
            )
            self.status_label.setStyleSheet(
                "color: #8e8e93; background: transparent;"
            )

        elif age is not None and age <= 180:
            self.status_label.setText(
                tr("peer_card.connected")
            )
            self.status_label.setStyleSheet(
                "color: #30b566; background: transparent;"
            )
            self.status_dot.set_color("#30b566")

            if (
                self.status_dot_animation.state()
                != QPropertyAnimation.State.Running
            ):
                self.status_dot_animation.start()

        elif peer.latest_handshake > 0:
            self.status_dot_animation.stop()
            self.status_dot.set_dot_size(10.0)

            self.status_label.setText(
                tr("peer_card.inactive")
            )
            self.status_label.setStyleSheet(
                "color: #c77800; background: transparent;"
            )
            self.status_dot.set_color("#c77800")

        else:
            self.status_dot_animation.stop()
            self.status_dot.set_dot_size(10.0)

            self.status_label.setText(
                tr("peer_card.status_no_handshake")
            )
            self.status_label.setStyleSheet(
                "color: #8e8e93; background: transparent;"
            )
            self.status_dot.set_color("#8e8e93")

        self.endpoint_value.setText(peer.endpoint or "—")
        self.allowed_ips_value.setText(peer.allowed_ips or "—")
        self.public_key_value.setText(
            shorten_key(peer.public_key)
        )
        self.public_key_value.setToolTip(peer.public_key)

        if tunnel_active:
            self.handshake_value.setText(
                format_handshake(peer.latest_handshake)
            )

            self.rx_label.setText(
                f"↓  {tr('peer_card.rx')}  "
                f"{format_bytes(peer.rx_bytes)}"
            )
            self.tx_label.setText(
                f"↑  {tr('peer_card.tx')}  "
                f"{format_bytes(peer.tx_bytes)}"
            )
        else:
            self.handshake_value.setText("—")
            self.rx_label.setText(
                f"↓  {tr('peer_card.rx')}  —"
            )
            self.tx_label.setText(
                f"↑  {tr('peer_card.tx')}  —"
            )
