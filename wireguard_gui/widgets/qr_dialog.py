from __future__ import annotations

from io import BytesIO

import qrcode

from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import (
    QDialog,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

from wireguard_gui.i18n import tr


class QrConfigDialog(QDialog):
    def __init__(
        self,
        config_text: str,
        title: str | None = None,
        parent: QWidget | None = None,
    ) -> None:
        super().__init__(parent)

        self.config_text = config_text

        self.setWindowTitle(
            title or tr("qr.window_title")
        )
        self.setModal(True)
        self.resize(600, 560)
        self.setMinimumSize(560, 520)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(28, 24, 28, 24)
        layout.setSpacing(16)

        heading = QLabel(
            tr("qr.heading")
        )
        heading.setObjectName("qrTitle")
        heading.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        help_label = QLabel(
            tr("qr.help")
        )
        help_label.setObjectName("qrHelp")
        help_label.setWordWrap(True)
        help_label.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        warning = QLabel(
            tr("qr.warning")
        )
        warning.setObjectName("qrWarning")
        warning.setWordWrap(True)
        warning.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        self.qr_label = QLabel()
        self.qr_label.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        qr_pixmap = self._build_qr_pixmap(
            config_text
        )

        self.qr_label.setPixmap(
            qr_pixmap.scaled(
                320,
                320,
                Qt.AspectRatioMode.KeepAspectRatio,
                Qt.TransformationMode.SmoothTransformation,
            )
        )

        close_button = QPushButton(tr("qr.done"))
        close_button.setObjectName("primaryButton")
        close_button.clicked.connect(self.accept)

        layout.addWidget(heading)
        layout.addWidget(help_label)
        layout.addWidget(self.qr_label)
        layout.addWidget(warning)
        layout.addWidget(close_button)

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

            QLabel#qrTitle {
                color: #1d1d1f;
                font-size: 22px;
                font-weight: 750;
            }

            QLabel#qrHelp {
                color: #6e6e73;
                font-size: 12px;
            }

            QLabel#qrWarning {
                color: #b05a00;
                font-size: 11px;
                font-weight: 600;
            }

            QPushButton {
                min-height: 40px;
                border-radius: 9px;
                padding: 0 18px;
                font-weight: 700;
            }

            QPushButton#primaryButton {
                color: #ffffff;
                background: #0071e3;
                border: 1px solid #0071e3;
            }

            QPushButton#primaryButton:hover {
                background: #0077ed;
            }
            """
        )

    def _build_qr_pixmap(
        self,
        text: str,
    ) -> QPixmap:
        qr = qrcode.QRCode(
            version=None,
            error_correction=(
                qrcode.constants.ERROR_CORRECT_M
            ),
            box_size=8,
            border=4,
        )

        qr.add_data(text)
        qr.make(fit=True)

        image = qr.make_image(
            fill_color="black",
            back_color="white",
        )

        buffer = BytesIO()
        image.save(buffer, format="PNG")

        pixmap = QPixmap()
        pixmap.loadFromData(
            buffer.getvalue(),
            "PNG",
        )

        return pixmap
