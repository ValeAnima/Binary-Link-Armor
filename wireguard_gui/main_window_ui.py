from __future__ import annotations

from pathlib import Path

from typing import TYPE_CHECKING

from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import (
    QFrame,
    QGridLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QScrollArea,
    QVBoxLayout,
    QWidget,
)

from PySide6.QtCore import QEasingCurve, QPropertyAnimation

from wireguard_gui.widgets.pulsing_dot import PulsingDot
from wireguard_gui.widgets.metric_card import MetricCard
from wireguard_gui.widgets.clean_combo_box import CleanComboBox
from wireguard_gui.i18n import (
    LANGUAGES,
    get_language,
    set_language,
    tr,
)

if TYPE_CHECKING:
    from wireguard_gui.main_window import MainWindow


class MainWindowUiMixin:
    def build_ui(self: MainWindow) -> None:
        root = QWidget()
        root.setObjectName("root")
        self.setCentralWidget(root)

        root_layout = QVBoxLayout(root)
        root_layout.setContentsMargins(
            24,
            20,
            24,
            24,
        )
        root_layout.setSpacing(18)

        root_layout.addLayout(
            self.build_header()
        )

        body_layout = QHBoxLayout()
        body_layout.setSpacing(18)

        body_layout.addWidget(
            self.build_sidebar()
        )
        body_layout.addWidget(
            self.build_details_panel(),
            1,
        )

        root_layout.addLayout(
            body_layout,
            1,
        )

    def build_header(
        self: MainWindow,
    ) -> QHBoxLayout:
        header_layout = QHBoxLayout()
        header_layout.setSpacing(12)

        logo = QLabel()
        logo.setObjectName("appLogo")
        logo.setFixedSize(128, 128)

        logo_path = (
            Path(__file__).resolve().parent.parent
            / "assets"
            / "binary-link-armor_transparent.png"
        )

        if logo_path.is_file():
            pixmap = QPixmap(str(logo_path))
            logo.setPixmap(
                pixmap.scaled(
                    128,
                    128,
                    Qt.AspectRatioMode.KeepAspectRatio,
                    Qt.TransformationMode.SmoothTransformation,
                )
            )

        title_layout = QVBoxLayout()
        title_layout.setSpacing(0)
        title_layout.setContentsMargins(
            0,
            24,
            0,
            0,
        )
        title_layout.setAlignment(
            Qt.AlignmentFlag.AlignTop
        )

        title = QLabel("Binary Link Armor")
        title.setObjectName("appTitle")

        self.app_subtitle = QLabel(
            tr("app.subtitle")
        )
        self.app_subtitle.setObjectName(
            "appSubtitle"
        )
        self.app_subtitle.setContentsMargins(
            0,
            -4,
            0,
            0,
        )

        title_layout.addWidget(title)
        title_layout.addWidget(
            self.app_subtitle
        )

        self.global_status = QLabel(
            tr("app.checking")
        )
        self.global_status.setObjectName(
            "globalStatus"
        )

        self.language_combo = CleanComboBox()
        self.language_combo.setObjectName(
            "languageSelector"
        )
        self.language_combo.setFixedWidth(150)
        self.language_combo.setFixedHeight(40)
        self.global_status.setFixedHeight(40)

        for code, language in LANGUAGES.items():
            self.language_combo.addItem(
                language["name"],
                code,
            )

        current_index = (
            self.language_combo.findData(
                get_language()
            )
        )

        if current_index >= 0:
            self.language_combo.setCurrentIndex(
                current_index
            )

        self.language_combo.currentIndexChanged.connect(
            self.on_language_changed
        )

        header_layout.addWidget(
            logo,
            0,
            Qt.AlignmentFlag.AlignVCenter,
        )
        header_layout.addLayout(title_layout)
        header_layout.addStretch()

        header_layout.addWidget(
            self.global_status,
            0,
            Qt.AlignmentFlag.AlignVCenter,
        )
        header_layout.addWidget(
            self.language_combo,
            0,
            Qt.AlignmentFlag.AlignVCenter,
        )

        return header_layout

    def on_language_changed(
        self: MainWindow,
        index: int,
    ) -> None:
        language = self.language_combo.itemData(
            index
        )

        if not language:
            return

        if language == get_language():
            return

        set_language(language)
        self.retranslate_ui()

    def retranslate_ui(
        self: MainWindow,
    ) -> None:
        self.app_subtitle.setText(
            tr("app.subtitle")
        )

        self.tunnels_heading.setText(
            tr("sidebar.tunnels")
        )
        self.add_tunnel_button.setText(
            tr("sidebar.add_tunnel")
        )
        self.import_tunnel_button.setText(
            tr("sidebar.import_tunnel")
        )
        self.refresh_button.setText(
            tr("sidebar.refresh")
        )

        self.address_card.set_title(
            tr("metric.address_title")
        )
        self.handshake_card.set_title(
            tr("metric.handshake_title")
        )
        self.rx_card.set_title(
            tr("metric.rx_title")
        )
        self.tx_card.set_title(
            tr("metric.tx_title")
        )

        self.add_device_button.setText(
            tr("peer.add_device")
        )
        self.edit_button.setText(
            tr("tunnel.edit")
        )
        self.delete_button.setText(
            tr("tunnel.delete")
        )

        if hasattr(self, "_peer_cards"):
            for card in self._peer_cards.values():
                card.retranslate()

        # Dynamic texts are rebuilt by the normal
        # refresh/display path.
        self.refresh_tunnels()

    def build_sidebar(
        self: MainWindow,
    ) -> QFrame:
        sidebar = QFrame()
        sidebar.setObjectName("sidebar")
        sidebar.setFixedWidth(285)

        layout = QVBoxLayout(sidebar)
        layout.setContentsMargins(
            16,
            17,
            16,
            16,
        )
        layout.setSpacing(12)

        self.tunnels_heading = QLabel(
            tr("sidebar.tunnels")
        )
        self.tunnels_heading.setObjectName(
            "sectionHeading"
        )

        self.tunnels_container = QWidget()
        self.tunnels_container.setObjectName(
            "transparentWidget"
        )

        self.tunnels_layout = QVBoxLayout(
            self.tunnels_container
        )
        self.tunnels_layout.setContentsMargins(
            0,
            0,
            0,
            0,
        )
        self.tunnels_layout.setSpacing(7)
        self.tunnels_layout.addStretch()

        tunnels_scroll = QScrollArea()
        tunnels_scroll.setObjectName(
            "tunnelsScroll"
        )
        tunnels_scroll.setWidgetResizable(True)
        tunnels_scroll.setHorizontalScrollBarPolicy(
            Qt.ScrollBarPolicy.ScrollBarAlwaysOff
        )
        tunnels_scroll.setWidget(
            self.tunnels_container
        )

        self.add_tunnel_button = QPushButton(
            tr("sidebar.add_tunnel")
        )
        self.add_tunnel_button.setObjectName(
            "secondaryButton"
        )
        self.add_tunnel_button.clicked.connect(
            self.create_new_tunnel
        )

        self.import_tunnel_button = QPushButton(
            tr("sidebar.import_tunnel")
        )
        self.import_tunnel_button.setObjectName(
            "secondaryButton"
        )
        self.import_tunnel_button.clicked.connect(
            self.import_tunnel_config
        )

        self.refresh_button = QPushButton(
            tr("sidebar.refresh")
        )
        self.refresh_button.setObjectName(
            "secondaryButton"
        )
        self.refresh_button.clicked.connect(
            self.refresh_tunnels
        )

        layout.addWidget(
            self.tunnels_heading
        )
        layout.addWidget(
            tunnels_scroll,
            1,
        )
        layout.addWidget(
            self.add_tunnel_button
        )
        layout.addWidget(
            self.import_tunnel_button
        )
        layout.addWidget(
            self.refresh_button
        )

        return sidebar

    def build_details_panel(
        self: MainWindow,
    ) -> QFrame:
        details = QFrame()
        details.setObjectName("detailsPanel")

        layout = QVBoxLayout(details)
        layout.setContentsMargins(
            26,
            22,
            26,
            22,
        )
        layout.setSpacing(18)

        status_layout = QVBoxLayout()
        status_layout.setSpacing(3)

        self.connection_status_dot = PulsingDot()
        self.connection_status_dot.set_color("#778392")
        self.connection_status_dot.set_dot_size(10.0)

        self.connection_status_dot_animation = QPropertyAnimation(
            self.connection_status_dot,
            b"dotSize",
            self,
        )
        self.connection_status_dot_animation.setDuration(2600)
        self.connection_status_dot_animation.setStartValue(10.0)
        self.connection_status_dot_animation.setKeyValueAt(
            0.5,
            5.5,
        )
        self.connection_status_dot_animation.setEndValue(10.0)
        self.connection_status_dot_animation.setEasingCurve(
            QEasingCurve.Type.InOutSine
        )
        self.connection_status_dot_animation.setLoopCount(-1)

        self.connection_status = QLabel(
            tr("tunnel.disconnected_status")
        )
        self.connection_status.setObjectName(
            "connectionStatus"
        )

        connection_status_layout = QHBoxLayout()
        connection_status_layout.setContentsMargins(
            0,
            0,
            0,
            0,
        )
        connection_status_layout.setSpacing(4)
        connection_status_layout.addWidget(
            self.connection_status_dot
        )
        connection_status_layout.addWidget(
            self.connection_status
        )
        connection_status_layout.addStretch()

        self.tunnel_name_label = QLabel(
            "Wybierz tunel"
        )
        self.tunnel_name_label.setObjectName(
            "selectedTunnelName"
        )

        self.status_description = QLabel(
            "Wybierz tunel z listy po lewej stronie."
        )
        self.status_description.setObjectName(
            "statusDescription"
        )

        status_layout.addLayout(
            connection_status_layout
        )
        status_layout.addWidget(
            self.tunnel_name_label
        )
        status_layout.addWidget(
            self.status_description
        )

        layout.addLayout(status_layout)

        metrics_layout = QGridLayout()
        metrics_layout.setHorizontalSpacing(12)
        metrics_layout.setVerticalSpacing(12)

        self.address_card = MetricCard(
            tr("metric.address_title"),
            "—",
            description=tr("metric.address"),
        )
        self.handshake_card = MetricCard(
            tr("metric.handshake_title"),
            "—",
            description=tr("metric.handshake_description"),
        )
        self.rx_card = MetricCard(
            tr("metric.rx_title"),
            "0 B",
            description="Transfer RX",
        )
        self.tx_card = MetricCard(
            tr("metric.tx_title"),
            "0 B",
            description="Transfer TX",
        )

        metrics_layout.addWidget(
            self.address_card,
            0,
            0,
        )
        metrics_layout.addWidget(
            self.handshake_card,
            0,
            1,
        )
        metrics_layout.addWidget(
            self.rx_card,
            0,
            2,
        )
        metrics_layout.addWidget(
            self.tx_card,
            0,
            3,
        )

        for column in range(4):
            metrics_layout.setColumnStretch(
                column,
                1,
            )

        layout.addLayout(metrics_layout)

        peers_header_layout = QHBoxLayout()

        peers_heading = QLabel(tr("peer.section_title"))
        peers_heading.setObjectName(
            "sectionHeading"
        )

        self.peers_count_label = QLabel("")
        self.peers_count_label.setObjectName(
            "peersCount"
        )

        self.add_device_button = QPushButton(
            tr("peer.add_device")
        )
        self.add_device_button.setObjectName(
            "secondaryButton"
        )
        self.add_device_button.setEnabled(False)
        self.add_device_button.clicked.connect(
            self.add_device_to_selected_tunnel
        )

        peers_header_layout.addWidget(
            peers_heading
        )
        peers_header_layout.addStretch()
        peers_header_layout.addWidget(
            self.peers_count_label
        )
        peers_header_layout.addWidget(
            self.add_device_button
        )

        layout.addLayout(
            peers_header_layout
        )

        self.peers_scroll = QScrollArea()
        self.peers_scroll.setObjectName(
            "peersScroll"
        )
        self.peers_scroll.setWidgetResizable(
            True
        )
        self.peers_scroll.setHorizontalScrollBarPolicy(
            Qt.ScrollBarPolicy.ScrollBarAlwaysOff
        )

        self.peers_container = QWidget()
        self.peers_container.setObjectName(
            "transparentWidget"
        )

        self.peers_layout = QVBoxLayout(
            self.peers_container
        )
        self.peers_layout.setContentsMargins(
            0,
            0,
            0,
            0,
        )
        self.peers_layout.setSpacing(10)
        self.peers_layout.addStretch()

        self.peers_scroll.setWidget(
            self.peers_container
        )

        layout.addWidget(
            self.peers_scroll,
            1,
        )

        self.empty_state = QLabel(
            tr("peer.connect_hint")
        )
        self.empty_state.setObjectName(
            "emptyState"
        )
        self.empty_state.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )
        self.empty_state.setWordWrap(True)

        layout.addWidget(
            self.empty_state,
            1,
        )

        self.error_label = QLabel("")
        self.error_label.setObjectName(
            "errorLabel"
        )
        self.error_label.setWordWrap(True)

        layout.addWidget(self.error_label)

        actions_layout = QHBoxLayout()

        self.edit_button = QPushButton(
            tr("tunnel.edit")
        )

        self.delete_button = QPushButton(
            tr("tunnel.delete")
        )
        self.delete_button.setObjectName(
            "secondaryButton"
        )
        self.delete_button.clicked.connect(
            self.delete_selected_tunnel
        )
        self.edit_button.setObjectName(
            "secondaryButton"
        )
        self.edit_button.setMinimumWidth(190)
        self.edit_button.clicked.connect(
            self.edit_selected_tunnel
        )
        self.edit_button.setEnabled(False)

        self.action_button = QPushButton(
            tr("peer.connect_button")
        )
        self.action_button.setObjectName(
            "primaryButton"
        )
        self.action_button.setMinimumWidth(180)
        self.action_button.clicked.connect(
            self.toggle_selected_tunnel
        )
        self.action_button.setEnabled(False)

        actions_layout.addWidget(
            self.edit_button
        )
        actions_layout.addWidget(
            self.delete_button
        )
        actions_layout.addStretch()
        actions_layout.addWidget(
            self.action_button
        )

        layout.addLayout(actions_layout)

        self.peers_scroll.hide()

        return details
