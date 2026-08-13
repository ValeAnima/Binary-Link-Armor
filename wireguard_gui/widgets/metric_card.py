from __future__ import annotations

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QFrame,
    QLabel,
    QVBoxLayout,
)


class MetricCard(QFrame):
    def __init__(
        self,
        title: str,
        value: str = "—",
        *,
        description: str = "",
        parent=None,
    ) -> None:
        super().__init__(parent)

        self.setObjectName("metricCard")
        self.setMinimumHeight(112)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(16, 14, 16, 14)
        layout.setSpacing(6)

        self.title_label = QLabel(title.upper())
        self.title_label.setObjectName("metricTitle")

        self.value_label = QLabel(value)
        self.value_label.setObjectName("metricValue")
        self.value_label.setWordWrap(True)
        self.value_label.setTextInteractionFlags(
            Qt.TextInteractionFlag.TextSelectableByMouse
        )

        self.description_label = QLabel(description)
        self.description_label.setObjectName("metricDescription")
        self.description_label.setWordWrap(True)

        layout.addWidget(self.title_label)
        layout.addWidget(self.value_label)
        layout.addStretch()
        layout.addWidget(self.description_label)

        self.setStyleSheet(
            """
            QFrame#metricCard {
                background: #f9f9fb;
                border: 1px solid #dedee3;
                border-radius: 12px;
            }

            QLabel {
                background: transparent;
            }

            QLabel#metricTitle {
                color: #86868b;
                font-size: 11px;
                font-weight: 700;
            }

            QLabel#metricValue {
                color: #1d1d1f;
                font-size: 18px;
                font-weight: 700;
            }

            QLabel#metricDescription {
                color: #6e6e73;
                font-size: 11px;
            }
            """
        )

    def set_title(
        self,
        title: str,
    ) -> None:
        self.title_label.setText(
            title.upper()
        )

    def set_value(
        self,
        value: str,
        description: str | None = None,
    ) -> None:
        self.value_label.setText(value)

        if description is not None:
            self.description_label.setText(description)