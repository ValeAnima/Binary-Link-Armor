from __future__ import annotations

from PySide6.QtCore import (
    QEasingCurve,
    QPropertyAnimation,
    Qt,
    Signal,
)
from PySide6.QtGui import QColor, QMouseEvent
from PySide6.QtWidgets import (
    QFrame,
    QHBoxLayout,
    QLabel,
    QVBoxLayout,
)

from wireguard_gui.backend.models import Tunnel
from wireguard_gui.i18n import tr
from wireguard_gui.widgets.pulsing_dot import PulsingDot


class TunnelCard(QFrame):
    clicked = Signal(str)

    def __init__(
        self,
        tunnel: Tunnel,
        *,
        selected: bool = False,
        parent=None,
    ) -> None:
        super().__init__(parent)

        self.tunnel_name = tunnel.name
        self._selected = selected
        self._active = tunnel.active

        self.setObjectName("tunnelCard")
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setMinimumHeight(72)

        self.build_ui()
        self.update_tunnel(tunnel)
        self.set_selected(selected)

    def build_ui(self) -> None:
        layout = QHBoxLayout(self)
        layout.setContentsMargins(14, 11, 14, 11)
        layout.setSpacing(12)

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

        text_layout = QVBoxLayout()
        text_layout.setContentsMargins(0, 0, 0, 0)
        text_layout.setSpacing(3)

        self.name_label = QLabel()
        self.name_label.setObjectName("tunnelCardName")

        self.subtitle_label = QLabel()
        self.subtitle_label.setObjectName("tunnelCardSubtitle")

        text_layout.addWidget(self.name_label)
        text_layout.addWidget(self.subtitle_label)

        layout.addWidget(self.status_dot)
        layout.addLayout(text_layout, 1)

    def update_tunnel(self, tunnel: Tunnel) -> None:
        self.tunnel_name = tunnel.name
        self._active = tunnel.active

        self.name_label.setText(tunnel.name)

        if tunnel.active:
            self.status_dot.set_color("#30b566")

            if (
                self.status_dot_animation.state()
                != QPropertyAnimation.State.Running
            ):
                self.status_dot_animation.start()
            self.subtitle_label.setText(
                tunnel.interface_address
            or tr("tunnel.card_active")
            )
        else:
            self.status_dot_animation.stop()
            self.status_dot.set_dot_size(10.0)
            self.status_dot.set_color("#8e8e93")
            self.subtitle_label.setText(
            tr("tunnel.card_disconnected")
        )

        self.apply_state_style()

    def set_selected(self, selected: bool) -> None:
        self._selected = selected
        self.apply_state_style()

    def apply_state_style(self) -> None:
        if self._selected:
            self.setStyleSheet(
                """
                QFrame#tunnelCard {
                    background: #eaf3ff;
                    border: 1px solid #9bc7f7;
                    border-radius: 11px;
                }

                QLabel {
                    background: transparent;
                }

                QLabel#tunnelCardName {
                    color: #0b57a4;
                    font-size: 15px;
                    font-weight: 700;
                }

                QLabel#tunnelCardSubtitle {
                    color: #51779f;
                    font-size: 12px;
                }
                """
            )
        else:
            self.setStyleSheet(
                """
                QFrame#tunnelCard {
                    background: transparent;
                    border: 1px solid transparent;
                    border-radius: 11px;
                }

                QFrame#tunnelCard:hover {
                    background: #f5f7fa;
                    border-color: #e1e5ea;
                }

                QLabel {
                    background: transparent;
                }

                QLabel#tunnelCardName {
                    color: #1d1d1f;
                    font-size: 15px;
                    font-weight: 650;
                }

                QLabel#tunnelCardSubtitle {
                    color: #86868b;
                    font-size: 12px;
                }
                """
            )

    def mousePressEvent(self, event: QMouseEvent) -> None:
        if event.button() == Qt.MouseButton.LeftButton:
            self.clicked.emit(self.tunnel_name)

        super().mousePressEvent(event)