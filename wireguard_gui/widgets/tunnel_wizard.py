from __future__ import annotations

from PySide6.QtWidgets import (
    QCheckBox,
    QComboBox,
    QDialog,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QScrollArea,
    QVBoxLayout,
    QWidget,
)

from wireguard_gui.i18n import tr

from wireguard_gui.config import (
    TunnelConfig,
    ValidationSeverity,
    serialize_config,
    validate_config,
)

from wireguard_gui.widgets.config_editor import (
    ConfigEditorDialog,
)
from wireguard_gui.widgets.toggle_switch import (
    ToggleSwitch,
)
from wireguard_gui.widgets.clean_combo_box import (
    CleanComboBox,
)
from wireguard_gui.widgets.clean_line_edit import (
    CleanLineEdit,
)


class TunnelWizardDialog(QDialog):
    def __init__(
        self,
        tunnel_name: str,
        private_key: str,
        parent: QWidget | None = None,
    ) -> None:
        super().__init__(parent)

        self.tunnel_name = tunnel_name
        self.private_key = private_key
        self.generated_config: str | None = None

        self.setWindowTitle(
            tr("wizard.window_title", name=tunnel_name)
        )
        self.resize(820, 700)
        self.setMinimumSize(700, 580)
        self.setModal(True)

        self.build_ui()
        self.apply_style()
        self.connect_validation()
        self.validate_current_config()

    def make_field(
        self,
        title: str,
        placeholder: str,
        help_text: str,
    ) -> tuple[QWidget, QLineEdit, QLabel]:
        container = QWidget()
        layout = QVBoxLayout(container)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(5)

        label = QLabel(title)
        label.setObjectName("fieldTitle")

        edit = CleanLineEdit()
        edit.setPlaceholderText(placeholder)

        help_label = QLabel(help_text)
        help_label.setObjectName("fieldHelp")
        help_label.setWordWrap(True)

        layout.addWidget(label)
        layout.addWidget(edit)
        layout.addWidget(help_label)

        return container, edit, help_label

    def build_ui(self) -> None:
        root = QVBoxLayout(self)
        root.setContentsMargins(24, 22, 24, 22)
        root.setSpacing(16)

        title = QLabel(tr("wizard.title"))
        title.setObjectName("wizardTitle")

        description = QLabel(
            tr("wizard.description")
        )
        description.setObjectName("wizardDescription")
        description.setWordWrap(True)

        root.addWidget(title)
        root.addWidget(description)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(
            QScrollArea.Shape.NoFrame
        )

        content = QWidget()
        layout = QVBoxLayout(content)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(16)

        interface_title = QLabel(tr("wizard.interface.title"))
        interface_title.setObjectName("sectionTitle")

        interface_help = QLabel(
            tr("wizard.interface.help")
        )
        interface_help.setObjectName("helpText")
        interface_help.setWordWrap(True)

        layout.addWidget(interface_title)
        layout.addWidget(interface_help)

        (
            address_widget,
            self.address_edit,
            self.address_help,
        ) = self.make_field(
            tr("wizard.address.title"),
            tr("wizard.address.placeholder"),
            tr("wizard.address.help"),
        )
        layout.addWidget(address_widget)

        dns_mode_widget = QWidget()
        dns_mode_layout = QVBoxLayout(
            dns_mode_widget
        )
        dns_mode_layout.setContentsMargins(
            0, 0, 0, 0
        )
        dns_mode_layout.setSpacing(5)

        dns_mode_title = QLabel(
            tr("wizard.dns_mode.title")
        )
        dns_mode_title.setObjectName("fieldTitle")

        self.dns_mode = CleanComboBox()
        self.dns_mode.addItem(
            tr("wizard.dns_mode.system"),
            "system",
        )
        self.dns_mode.addItem(
            tr("wizard.dns_mode.custom"),
            "custom",
        )

        self.dns_mode_help = QLabel(
            tr("wizard.dns_mode.system_help")
        )
        self.dns_mode_help.setObjectName(
            "fieldHelp"
        )
        self.dns_mode_help.setWordWrap(True)

        dns_mode_layout.addWidget(
            dns_mode_title
        )
        dns_mode_layout.addWidget(
            self.dns_mode
        )
        dns_mode_layout.addWidget(
            self.dns_mode_help
        )

        (
            dns_widget,
            self.dns_edit,
            self.dns_help,
        ) = self.make_field(
            tr("wizard.dns.title"),
            tr("wizard.dns.placeholder"),
            tr("wizard.dns.help"),
        )

        self.dns_widget = dns_widget

        layout.addWidget(dns_mode_widget)
        layout.addWidget(dns_widget)

        peer_title = QLabel(tr("wizard.peer.title"))
        peer_title.setObjectName("sectionTitle")

        peer_help = QLabel(
            tr("wizard.peer.help")
        )
        peer_help.setObjectName("helpText")
        peer_help.setWordWrap(True)

        layout.addSpacing(6)
        layout.addWidget(peer_title)
        layout.addWidget(peer_help)

        (
            public_key_widget,
            self.public_key_edit,
            self.public_key_help,
        ) = self.make_field(
            tr("wizard.public_key.title"),
            tr("wizard.public_key.placeholder"),
            tr("wizard.public_key.help"),
        )
        layout.addWidget(public_key_widget)

        (
            endpoint_widget,
            self.endpoint_edit,
            self.endpoint_help,
        ) = self.make_field(
            tr("wizard.endpoint.title"),
            tr("wizard.endpoint.placeholder"),
            tr("wizard.endpoint.help"),
        )
        layout.addWidget(endpoint_widget)

        routing_widget = QWidget()
        routing_layout = QVBoxLayout(routing_widget)
        routing_layout.setContentsMargins(0, 0, 0, 0)
        routing_layout.setSpacing(5)

        routing_title = QLabel(
            tr("wizard.routing.title")
        )
        routing_title.setObjectName("fieldTitle")

        self.routing_mode = CleanComboBox()
        self.routing_mode.addItem(
            tr("wizard.routing.remote"),
            "remote",
        )
        self.routing_mode.addItem(
            tr("wizard.routing.full"),
            "full",
        )
        self.routing_mode.addItem(
            tr("wizard.routing.custom"),
            "custom",
        )

        self.routing_help = QLabel(
            tr("wizard.routing.remote_help")
        )
        self.routing_help.setObjectName("fieldHelp")
        self.routing_help.setWordWrap(True)

        routing_layout.addWidget(routing_title)
        routing_layout.addWidget(self.routing_mode)
        routing_layout.addWidget(self.routing_help)

        (
            allowed_widget,
            self.allowed_ips_edit,
            self.allowed_ips_help,
        ) = self.make_field(
            tr("wizard.allowed.title"),
            tr("wizard.allowed.placeholder"),
            tr("wizard.allowed.help"),
        )

        layout.addWidget(routing_widget)
        layout.addWidget(allowed_widget)

        self.allowed_widget = allowed_widget

        keepalive_widget = QWidget()
        keepalive_layout = QVBoxLayout(
            keepalive_widget
        )
        keepalive_layout.setContentsMargins(
            0, 0, 0, 0
        )
        keepalive_layout.setSpacing(5)

        self.keepalive_checkbox = ToggleSwitch(
            tr("wizard.keepalive.title")
        )
        self.keepalive_checkbox.setChecked(True)

        self.keepalive_help = QLabel(
            tr("wizard.keepalive.help")
        )
        self.keepalive_help.setObjectName(
            "fieldHelp"
        )
        self.keepalive_help.setWordWrap(True)

        keepalive_layout.addWidget(
            self.keepalive_checkbox
        )
        keepalive_layout.addWidget(
            self.keepalive_help
        )

        layout.addWidget(keepalive_widget)

        scroll.setWidget(content)
        root.addWidget(scroll, 1)

        self.status_label = QLabel("")
        self.status_label.setObjectName("statusLabel")
        self.status_label.setWordWrap(True)
        root.addWidget(self.status_label)

        buttons = QHBoxLayout()

        self.advanced_button = QPushButton(
            tr("wizard.advanced")
        )
        self.advanced_button.setObjectName(
            "secondaryButton"
        )
        self.advanced_button.clicked.connect(
            self.open_advanced_editor
        )

        self.cancel_button = QPushButton(tr("wizard.cancel"))
        self.cancel_button.setObjectName(
            "secondaryButton"
        )
        self.cancel_button.clicked.connect(
            self.reject
        )

        self.create_button = QPushButton(
            tr("wizard.create")
        )
        self.create_button.setObjectName(
            "primaryButton"
        )
        self.create_button.clicked.connect(
            self.accept_if_valid
        )

        buttons.addWidget(self.advanced_button)
        buttons.addStretch()
        buttons.addWidget(self.cancel_button)
        buttons.addWidget(self.create_button)

        root.addLayout(buttons)

    def connect_validation(self) -> None:
        for field in (
            self.address_edit,
            self.dns_edit,
            self.public_key_edit,
            self.endpoint_edit,
            self.allowed_ips_edit,
        ):
            field.textChanged.connect(
                self.validate_current_config
            )

        self.dns_mode.currentIndexChanged.connect(
            self.on_dns_mode_changed
        )

        self.routing_mode.currentIndexChanged.connect(
            self.on_routing_mode_changed
        )

        self.keepalive_checkbox.toggled.connect(
            self.validate_current_config
        )

        self.on_dns_mode_changed()
        self.on_routing_mode_changed()

    def on_dns_mode_changed(self) -> None:
        mode = self.dns_mode.currentData()

        if mode == "custom":
            self.dns_widget.show()
            self.dns_mode_help.setText(
                tr("wizard.dns_mode.custom_help")
            )
        else:
            self.dns_widget.hide()
            self.dns_mode_help.setText(
                tr("wizard.dns_mode.system_help")
            )

        self.validate_current_config()

    def on_routing_mode_changed(self) -> None:
        mode = self.routing_mode.currentData()

        if mode == "remote":
            self.allowed_widget.show()
            self.allowed_ips_edit.setPlaceholderText(
                tr("wizard.allowed.placeholder")
            )
            self.allowed_ips_help.setText(
                tr("wizard.allowed.help")
            )
            self.routing_help.setText(
                tr("wizard.routing.remote_help")
            )

        elif mode == "full":
            self.allowed_widget.hide()
            self.routing_help.setText(
                tr("wizard.routing.full_help")
            )

        else:
            self.allowed_widget.show()
            self.allowed_ips_edit.setPlaceholderText(
                tr("wizard.allowed.custom_placeholder")
            )
            self.allowed_ips_help.setText(
                tr("wizard.allowed.custom_help")
            )
            self.routing_help.setText(
                tr("wizard.routing.custom_help")
            )

        self.validate_current_config()

    def build_config(self) -> TunnelConfig:
        config = TunnelConfig(
            name=self.tunnel_name
        )

        config.interface.private_key = (
            self.private_key
        )

        address = self.address_edit.text().strip()
        if address:
            config.interface.addresses = [address]

        if self.dns_mode.currentData() == "custom":
            dns = self.dns_edit.text().strip()

            if dns:
                config.interface.dns_servers = [dns]

        # W kreatorze podstawowym jedna druga strona
        # połączenia jest obowiązkowa.
        peer = config.add_peer()

        peer.public_key = (
            self.public_key_edit.text().strip()
        )

        peer.endpoint = (
            self.endpoint_edit.text().strip()
        )

        routing_mode = self.routing_mode.currentData()

        if routing_mode == "full":
            peer.allowed_ips = [
                "0.0.0.0/0",
                "::/0",
            ]
        else:
            allowed_ips = (
                self.allowed_ips_edit.text().strip()
            )

            if allowed_ips:
                peer.allowed_ips = [
                    value.strip()
                    for value in allowed_ips.split(",")
                    if value.strip()
                ]

        if self.keepalive_checkbox.isChecked():
            peer.persistent_keepalive = 25

        return config

    def reset_field_messages(self) -> None:
        defaults = {
            self.address_help:
                tr("wizard.address.help"),
            self.dns_help:
                tr("wizard.dns.help"),
            self.public_key_help:
                tr("wizard.public_key.help"),
            self.endpoint_help:
                tr("wizard.endpoint.help"),
            self.allowed_ips_help:
                tr("wizard.allowed.help"),
        }

        for label, text in defaults.items():
            label.setText(text)
            label.setProperty("state", "normal")
            label.style().unpolish(label)
            label.style().polish(label)

    def friendly_issue_message(
        self,
        field: str,
        message_key: str,
        message_params: dict[str, object],
    ) -> str:
        replacements = {
            "peer.public_key":
                tr("wizard.validation.public_key"),
            "peer.endpoint":
                tr("wizard.validation.endpoint"),
            "peer.allowed_ips":
                tr("wizard.validation.allowed"),
            "peer.persistent_keepalive":
                tr("wizard.validation.keepalive"),
        }

        if field in replacements:
            return replacements[field]

        return tr(
            message_key,
            **message_params,
        )

    def label_for_issue(
        self,
        field: str,
    ) -> QLabel | None:
        mapping = {
            "interface.addresses":
                self.address_help,
            "interface.dns_servers":
                self.dns_help,
            "peer.public_key":
                self.public_key_help,
            "peer.endpoint":
                self.endpoint_help,
            "peer.allowed_ips":
                self.allowed_ips_help,
        }

        return mapping.get(field)

    def validate_current_config(self) -> bool:
        self.reset_field_messages()

        config = self.build_config()
        issues = validate_config(config)

        errors = [
            issue
            for issue in issues
            if (
                issue.severity
                is ValidationSeverity.ERROR
            )
        ]

        custom_dns_missing = (
            self.dns_mode.currentData() == "custom"
            and not self.dns_edit.text().strip()
        )

        address_missing = (
            not self.address_edit.text().strip()
        )

        endpoint_missing = (
            not self.endpoint_edit.text().strip()
        )

        remote_network_missing = (
            self.routing_mode.currentData() == "remote"
            and not self.allowed_ips_edit.text().strip()
        )

        warnings = [
            issue
            for issue in issues
            if (
                issue.severity
                is ValidationSeverity.WARNING
            )
        ]

        public_key_error = any(
            issue.field == "peer.public_key"
            and issue.severity
            is ValidationSeverity.ERROR
            for issue in issues
        )

        endpoint_error = any(
            issue.field == "peer.endpoint"
            and issue.severity
            is ValidationSeverity.ERROR
            for issue in issues
        )

        if (
            self.public_key_edit.text().strip()
            and not public_key_error
        ):
            self.public_key_help.setText(
                tr("wizard.validation.public_key_ok")
            )
            self.public_key_help.setProperty(
                "state",
                "ok",
            )
            self.public_key_help.style().unpolish(
                self.public_key_help
            )
            self.public_key_help.style().polish(
                self.public_key_help
            )

        if (
            self.endpoint_edit.text().strip()
            and not endpoint_error
        ):
            self.endpoint_help.setText(
                tr("wizard.validation.endpoint_ok")
            )
            self.endpoint_help.setProperty(
                "state",
                "ok",
            )
            self.endpoint_help.style().unpolish(
                self.endpoint_help
            )
            self.endpoint_help.style().polish(
                self.endpoint_help
            )

        for issue in issues:
            label = self.label_for_issue(
                issue.field
            )

            if label is None:
                continue

            label.setText(
                self.friendly_issue_message(
                    issue.field,
                    issue.message_key,
                    issue.message_params,
                )
            )

            state = (
                "error"
                if issue.severity
                is ValidationSeverity.ERROR
                else "warning"
            )

            label.setProperty("state", state)
            label.style().unpolish(label)
            label.style().polish(label)

        if address_missing:
            self.address_help.setText(
                tr("wizard.validation.address_missing")
            )
            self.address_help.setProperty(
                "state",
                "error",
            )
            self.address_help.style().unpolish(
                self.address_help
            )
            self.address_help.style().polish(
                self.address_help
            )

        if endpoint_missing:
            self.endpoint_help.setText(
                tr("wizard.validation.endpoint_missing")
            )
            self.endpoint_help.setProperty(
                "state",
                "error",
            )
            self.endpoint_help.style().unpolish(
                self.endpoint_help
            )
            self.endpoint_help.style().polish(
                self.endpoint_help
            )

        if remote_network_missing:
            self.allowed_ips_help.setText(
                tr("wizard.validation.network_missing")
            )
            self.allowed_ips_help.setProperty(
                "state",
                "error",
            )
            self.allowed_ips_help.style().unpolish(
                self.allowed_ips_help
            )
            self.allowed_ips_help.style().polish(
                self.allowed_ips_help
            )

        if custom_dns_missing:
            self.dns_help.setText(
                tr("wizard.validation.dns_missing")
            )
            self.dns_help.setProperty(
                "state",
                "error",
            )
            self.dns_help.style().unpolish(
                self.dns_help
            )
            self.dns_help.style().polish(
                self.dns_help
            )

        guided_errors = (
            custom_dns_missing
            or address_missing
            or endpoint_missing
            or remote_network_missing
        )

        if errors or guided_errors:
            self.create_button.setEnabled(False)
            self.status_label.setText(
                tr("wizard.status.errors")
            )
            self.status_label.setProperty(
                "state",
                "error",
            )
        elif warnings:
            self.create_button.setEnabled(True)
            self.status_label.setText(
                tr("wizard.status.warnings")
            )
            self.status_label.setProperty(
                "state",
                "warning",
            )
        else:
            self.create_button.setEnabled(True)
            self.status_label.setText(
                tr("wizard.status.ready")
            )
            self.status_label.setProperty(
                "state",
                "ok",
            )

        self.status_label.style().unpolish(
            self.status_label
        )
        self.status_label.style().polish(
            self.status_label
        )

        return (
            not errors
            and not custom_dns_missing
            and not address_missing
            and not endpoint_missing
            and not remote_network_missing
        )

    def open_advanced_editor(self) -> None:
        config = self.build_config()
        config_text = serialize_config(config)

        editor = ConfigEditorDialog(
            self.tunnel_name,
            config_text,
            self,
        )

        editor.setWindowTitle(
            tr("wizard.advanced_title", name=self.tunnel_name)
        )

        if not editor.exec():
            return

        if editor.accepted_content is None:
            return

        self.generated_config = (
            editor.accepted_content
        )

        self.accept()

    def accept_if_valid(self) -> None:
        if not self.validate_current_config():
            return

        config = self.build_config()
        self.generated_config = serialize_config(
            config
        )
        self.accept()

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
                background: transparent;
            }

            QLabel#wizardTitle {
                color: #1d1d1f;
                font-size: 24px;
                font-weight: 750;
            }

            QLabel#wizardDescription,
            QLabel#helpText {
                color: #6e6e73;
                font-size: 12px;
            }

            QLabel#sectionTitle {
                color: #1d1d1f;
                font-size: 17px;
                font-weight: 700;
            }

            QLabel#fieldTitle {
                color: #1d1d1f;
                font-size: 13px;
                font-weight: 700;
            }

            QLabel#fieldHelp {
                color: #86868b;
                font-size: 11px;
            }

            QLabel#fieldHelp[state="error"] {
                color: #d70015;
            }

            QLabel#fieldHelp[state="warning"] {
                color: #b05a00;
            }

            QLabel#fieldHelp[state="ok"] {
                color: #248a3d;
            }

            QLabel#statusLabel {
                font-size: 12px;
                font-weight: 650;
            }

            QLabel#statusLabel[state="error"] {
                color: #d70015;
            }

            QLabel#statusLabel[state="warning"] {
                color: #b05a00;
            }

            QLabel#statusLabel[state="ok"] {
                color: #248a3d;
            }

            QComboBox {
                min-height: 38px;
                color: #1d1d1f;
                background: #ffffff;
                border: 1px solid #d2d2d7;
                border-radius: 10px;
                padding: 0 38px 0 12px;
            }

            QComboBox:hover {
                border-color: #b8b8bd;
            }

            QComboBox:focus {
                border-color: #c7c7cc;
            }

            QComboBox::drop-down {
                width: 34px;
                border: none;
                background: transparent;
            }

            QComboBox::down-arrow {
                image: none;
                width: 0px;
                height: 0px;
            }

            QComboBox QAbstractItemView {
                color: #1d1d1f;
                background: #ffffff;
                border: 1px solid #d2d2d7;
                selection-color: #1d1d1f;
                selection-background-color: #eaf3ff;
                outline: none;
                padding: 4px;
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

            QLineEdit:hover {
                border-color: #b8b8bd;
            }

            QLineEdit:focus {
                border: 1px solid #0071e3;
            }

            QLineEdit:disabled {
                color: #a1a1a6;
                background: #ededf0;
            }

            QPushButton {
                min-height: 38px;
                border-radius: 9px;
                padding: 0 18px;
                font-weight: 700;
            }

            QPushButton#secondaryButton {
                color: #1d1d1f;
                background: #f2f2f7;
                border: 1px solid #d2d2d7;
            }

            QPushButton#secondaryButton:hover {
                background: #e9e9ee;
                border-color: #c5c5ca;
            }

            QPushButton#secondaryButton:pressed {
                background: #dedee3;
            }

            QPushButton#primaryButton {
                color: #ffffff;
                background: #0071e3;
                border: 1px solid #0071e3;
            }

            QPushButton#primaryButton:hover {
                background: #0077ed;
                border-color: #0077ed;
            }

            QPushButton#primaryButton:pressed {
                background: #0068d1;
            }

            QPushButton#primaryButton:disabled {
                color: #a1a1a6;
                background: #ededf0;
                border-color: #dedee3;
            }

            QScrollArea {
                background: transparent;
                border: none;
            }

            QScrollArea > QWidget > QWidget {
                background: transparent;
            }

            QScrollBar:vertical {
                background: transparent;
                width: 9px;
                margin: 3px;
            }

            QScrollBar::handle:vertical {
                background: #c7c7cc;
                border-radius: 4px;
                min-height: 30px;
            }

            QScrollBar::handle:vertical:hover {
                background: #aeaeb2;
            }

            QScrollBar::add-line:vertical,
            QScrollBar::sub-line:vertical {
                height: 0;
            }
            """
        )
