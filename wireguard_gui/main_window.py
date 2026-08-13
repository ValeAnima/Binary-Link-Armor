from __future__ import annotations

from PySide6.QtCore import QTimer
from PySide6.QtWidgets import QMainWindow

from wireguard_gui.backend.models import Tunnel
from wireguard_gui.main_window_actions import (
    MainWindowActionsMixin,
)
from wireguard_gui.main_window_editor import (
    MainWindowEditorMixin,
)
from wireguard_gui.main_window_refresh import (
    MainWindowRefreshMixin,
)
from wireguard_gui.main_window_style import (
    MainWindowStyleMixin,
)
from wireguard_gui.main_window_ui import (
    MainWindowUiMixin,
)
from wireguard_gui.widgets.tunnel_card import TunnelCard


class MainWindow(
    MainWindowUiMixin,
    MainWindowRefreshMixin,
    MainWindowActionsMixin,
    MainWindowEditorMixin,
    MainWindowStyleMixin,
    QMainWindow,
):
    def __init__(self) -> None:
        super().__init__()

        self.tunnels: dict[str, Tunnel] = {}
        self.tunnel_cards: dict[str, TunnelCard] = {}
        self.selected_tunnel: str | None = None

        self.setWindowTitle("Binary Link Armor")
        self.resize(1280, 780)
        self.setMinimumSize(980, 640)

        self.build_ui()
        self.apply_style()

        self.refresh_timer = QTimer(self)
        self.refresh_timer.timeout.connect(
            self.refresh_tunnels
        )
        self.refresh_timer.start(5000)

        self.refresh_tunnels()