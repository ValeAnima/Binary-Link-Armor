from __future__ import annotations

from ipaddress import ip_interface

from wireguard_gui.i18n import tr

from PySide6.QtCore import Qt

from PySide6.QtWidgets import (
    QDialog,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QScrollArea,
    QVBoxLayout,
    QWidget,
)

from wireguard_gui.widgets.clean_combo_box import (
    CleanComboBox,
)
from wireguard_gui.widgets.clean_line_edit import (
    CleanLineEdit,
)
from wireguard_gui.widgets.toggle_switch import (
    ToggleSwitch,
)


class DeviceProvisionDialog(QDialog):
    def __init__(
        self,
        tunnel_name: str,
        parent: QWidget | None = None,
    ) -> None:
        super().__init__(parent)

        self.tunnel_name = tunnel_name

        self.setWindowTitle(
            tr("device.window_title", tunnel=tunnel_name)
        )
        self.resize(620, 670)
        self.setMinimumSize(560, 600)
        self.setModal(True)

        self.build_ui()
        self.apply_style()
        self.connect_validation()
        self.update_dynamic_fields()
        self.validate_form()

    def make_field(
        self,
        title: str,
        placeholder: str,
        help_text: str,
    ):
        container = QWidget()
        layout = QVBoxLayout(container)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(5)

        label = QLabel(title)
        label.setObjectName("fieldTitle")

        edit = CleanLineEdit()
        edit.setPlaceholderText(placeholder)
        edit.setFixedHeight(40)

        help_label = QLabel(help_text)
        help_label.setObjectName("fieldHelp")
        help_label.setWordWrap(True)

        layout.addWidget(label)
        layout.addWidget(edit)
        layout.addWidget(help_label)

        return container, edit, help_label

    def build_ui(self) -> None:
        root = QVBoxLayout(self)
        root.setContentsMargins(
            24, 22, 24, 22
        )
        root.setSpacing(14)

        title = QLabel(tr("device.title"))
        title.setObjectName("dialogTitle")

        description = QLabel(
            tr("device.description", tunnel=self.tunnel_name)
        )
        description.setObjectName(
            "dialogDescription"
        )
        description.setWordWrap(True)

        root.addWidget(title)
        root.addWidget(description)

        # Formularz przewijany niezależnie od
        # nagłówka oraz dolnych przycisków.
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(
            QScrollArea.Shape.NoFrame
        )
        scroll.setHorizontalScrollBarPolicy(
            Qt.ScrollBarPolicy.ScrollBarAlwaysOff
        )

        content = QWidget()
        content.setObjectName("provisionContent")
        form = QVBoxLayout(content)
        form.setContentsMargins(
            0, 4, 8, 4
        )
        form.setSpacing(14)

        (
            name_widget,
            self.name_edit,
            self.name_help,
        ) = self.make_field(
            tr("device.name.title"),
            tr("device.name.placeholder"),
            tr("device.name.help"),
        )
        form.addWidget(name_widget)

        (
            address_widget,
            self.address_edit,
            self.address_help,
        ) = self.make_field(
            tr("device.address.title"),
            tr("device.address.placeholder"),
            tr("device.address.help"),
        )
        form.addWidget(address_widget)

        (
            endpoint_widget,
            self.endpoint_edit,
            self.endpoint_help,
        ) = self.make_field(
            tr("device.endpoint.title"),
            tr("device.endpoint.placeholder"),
            tr("device.endpoint.help"),
        )
        form.addWidget(endpoint_widget)

        routing_title = QLabel(
            tr("device.routing.title")
        )
        routing_title.setObjectName(
            "fieldTitle"
        )

        self.routing_mode = CleanComboBox()
        self.routing_mode.setFixedHeight(40)
        self.routing_mode.addItem(
            tr("device.routing.remote"),
            "remote",
        )
        self.routing_mode.addItem(
            tr("device.routing.full"),
            "full",
        )
        self.routing_mode.addItem(
            tr("device.routing.custom"),
            "custom",
        )

        self.routing_help = QLabel(
            tr("device.routing.default_help")
        )
        self.routing_help.setObjectName(
            "fieldHelp"
        )
        self.routing_help.setWordWrap(True)

        form.addWidget(routing_title)
        form.addWidget(self.routing_mode)
        form.addWidget(self.routing_help)

        (
            allowed_widget,
            self.allowed_ips_edit,
            self.allowed_ips_help,
        ) = self.make_field(
            tr("device.allowed.title"),
            tr("device.allowed.placeholder"),
            tr("device.allowed.help"),
        )

        self.allowed_widget = allowed_widget
        form.addWidget(allowed_widget)

        dns_title = QLabel(tr("device.dns.title"))
        dns_title.setObjectName("fieldTitle")

        self.dns_mode = CleanComboBox()
        self.dns_mode.setFixedHeight(40)
        self.dns_mode.addItem(
            tr("device.dns.system"),
            "system",
        )
        self.dns_mode.addItem(
            tr("device.dns.custom"),
            "custom",
        )

        form.addWidget(dns_title)
        form.addWidget(self.dns_mode)

        (
            dns_widget,
            self.dns_edit,
            self.dns_help,
        ) = self.make_field(
            tr("device.dns_server.title"),
            tr("device.dns_server.placeholder"),
            tr("device.dns_server.help"),
        )

        self.dns_widget = dns_widget
        form.addWidget(dns_widget)

        self.keepalive = ToggleSwitch(
            tr("device.keepalive.title")
        )
        self.keepalive.setChecked(True)

        keepalive_help = QLabel(
            tr("device.keepalive.help")
        )
        keepalive_help.setObjectName(
            "fieldHelp"
        )
        keepalive_help.setWordWrap(True)

        form.addWidget(self.keepalive)
        form.addWidget(keepalive_help)
        form.addStretch()

        scroll.setWidget(content)
        root.addWidget(scroll, 1)

        self.status_label = QLabel("")
        self.status_label.setObjectName(
            "statusLabel"
        )
        self.status_label.setWordWrap(True)

        root.addWidget(self.status_label)

        buttons = QHBoxLayout()

        cancel = QPushButton(tr("device.cancel"))
        cancel.setObjectName(
            "secondaryButton"
        )
        cancel.clicked.connect(self.reject)

        self.create_button = QPushButton(
            tr("device.create")
        )
        self.create_button.setObjectName(
            "primaryButton"
        )
        self.create_button.clicked.connect(
            self.accept
        )

        buttons.addStretch()
        buttons.addWidget(cancel)
        buttons.addWidget(
            self.create_button
        )

        root.addLayout(buttons)

    def connect_validation(self) -> None:
        for field in (
            self.name_edit,
            self.address_edit,
            self.endpoint_edit,
            self.allowed_ips_edit,
            self.dns_edit,
        ):
            field.textChanged.connect(
                self.validate_form
            )

        self.routing_mode.currentIndexChanged.connect(
            self.update_dynamic_fields
        )
        self.dns_mode.currentIndexChanged.connect(
            self.update_dynamic_fields
        )

    def update_dynamic_fields(self) -> None:
        routing = self.routing_mode.currentData()

        if routing == "full":
            self.allowed_widget.hide()
            self.routing_help.setText(
                tr("device.routing.full_help")
            )
        else:
            self.allowed_widget.show()

            if routing == "remote":
                self.routing_help.setText(
                    tr("device.routing.remote_help")
                )
            else:
                self.routing_help.setText(
                    tr("device.routing.custom_help")
                )

        self.dns_widget.setVisible(
            self.dns_mode.currentData()
            == "custom"
        )

        self.validate_form()

    def validate_form(self) -> bool:
        errors: list[str] = []

        if not self.name_edit.text().strip():
            errors.append(
                tr("device.validation.name_missing")
            )

        address = (
            self.address_edit.text().strip()
        )

        if not address:
            errors.append(
                tr("device.validation.address_missing")
            )
        else:
            try:
                ip_interface(address)
            except ValueError:
                errors.append(
                    tr("device.validation.address_invalid")
                )

        endpoint = (
            self.endpoint_edit.text().strip()
        )

        if not endpoint:
            errors.append(
                tr("device.validation.endpoint_missing")
            )
        elif ":" not in endpoint:
            errors.append(
                tr("device.validation.endpoint_port")
            )

        if (
            self.routing_mode.currentData()
            != "full"
            and not
            self.allowed_ips_edit.text().strip()
        ):
            errors.append(
                tr("device.validation.network_missing")
            )

        if (
            self.dns_mode.currentData()
            == "custom"
            and not self.dns_edit.text().strip()
        ):
            errors.append(
                tr("device.validation.dns_missing")
            )

        if errors:
            self.status_label.setText(
                errors[0]
            )
            self.status_label.setProperty(
                "state",
                "error",
            )
            self.create_button.setEnabled(False)
        else:
            self.status_label.setText(
                tr("device.status.ready")
            )
            self.status_label.setProperty(
                "state",
                "ok",
            )
            self.create_button.setEnabled(True)

        self.status_label.style().unpolish(
            self.status_label
        )
        self.status_label.style().polish(
            self.status_label
        )

        return not errors

    @property
    def display_name(self) -> str:
        return self.name_edit.text().strip()

    @property
    def client_address(self) -> str:
        return self.address_edit.text().strip()

    @property
    def endpoint(self) -> str:
        return self.endpoint_edit.text().strip()

    @property
    def client_allowed_ips(self) -> list[str]:
        if (
            self.routing_mode.currentData()
            == "full"
        ):
            return [
                "0.0.0.0/0",
                "::/0",
            ]

        return [
            value.strip()
            for value
            in self.allowed_ips_edit.text().split(",")
            if value.strip()
        ]

    @property
    def dns_servers(self) -> list[str] | None:
        if (
            self.dns_mode.currentData()
            != "custom"
        ):
            return None

        value = self.dns_edit.text().strip()

        return [value] if value else None

    @property
    def persistent_keepalive(self) -> int | None:
        return 25 if self.keepalive.isChecked() else None

    def apply_style(self) -> None:
        self.setStyleSheet(
            """
            QDialog {
                background: #f5f5f7;
                color: #1d1d1f;
                font-family: "Poppins", "Noto Sans",
                    sans-serif;
                font-size: 14px;
            }

            QLabel {
                background: transparent;
            }

            QLabel#dialogTitle {
                color: #1d1d1f;
                font-size: 23px;
                font-weight: 750;
            }

            QLabel#dialogDescription {
                color: #6e6e73;
                font-size: 12px;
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

            QLabel#statusLabel[state="error"] {
                color: #d70015;
                font-size: 12px;
                font-weight: 600;
            }

            QLabel#statusLabel[state="ok"] {
                color: #248a3d;
                font-size: 12px;
                font-weight: 600;
            }

            QScrollArea {
                background: transparent;
                border: none;
            }

            QScrollArea > QWidget > QWidget {
                background: transparent;
            }

            QWidget#provisionContent {
                background: #f5f5f7;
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

            QLineEdit,
            QComboBox {
                min-height: 38px;
                color: #1d1d1f;
                background: #ffffff;
                border: 1px solid #d2d2d7;
                border-radius: 9px;
                padding: 0 10px;
            }

            QLineEdit:focus,
            QComboBox:focus {
                border-color: #c7c7cc;
            }

            QComboBox {
                padding-right: 38px;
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
                selection-background-color: #eaf3ff;
                outline: none;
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

            QPushButton#primaryButton {
                color: #ffffff;
                background: #0071e3;
                border: 1px solid #0071e3;
            }

            QPushButton#primaryButton:disabled {
                color: #a1a1a6;
                background: #ededf0;
                border-color: #dedee3;
            }
            """
        )
