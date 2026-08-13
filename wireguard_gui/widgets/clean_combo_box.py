from __future__ import annotations

from PySide6.QtCore import QPoint, QPointF, Qt
from PySide6.QtGui import QColor, QPainter, QPen
from PySide6.QtWidgets import (
    QComboBox,
    QFrame,
    QListWidget,
    QListWidgetItem,
    QVBoxLayout,
)


class _ComboPopup(QFrame):
    def __init__(
        self,
        combo: "CleanComboBox",
    ) -> None:
        super().__init__(
            None,
            Qt.WindowType.Popup
            | Qt.WindowType.FramelessWindowHint,
        )

        self.combo = combo

        self.setAttribute(
            Qt.WidgetAttribute.WA_TranslucentBackground,
            True,
        )

        self.setObjectName("cleanComboPopup")

        layout = QVBoxLayout(self)
        layout.setContentsMargins(
            0,
            0,
            0,
            0,
        )

        self.list_widget = QListWidget()
        self.list_widget.setObjectName(
            "cleanComboPopupList"
        )

        self.list_widget.setHorizontalScrollBarPolicy(
            Qt.ScrollBarPolicy.ScrollBarAlwaysOff
        )
        self.list_widget.setVerticalScrollBarPolicy(
            Qt.ScrollBarPolicy.ScrollBarAsNeeded
        )
        self.list_widget.setVerticalScrollMode(
            QListWidget.ScrollMode.ScrollPerPixel
        )

        self.list_widget.itemClicked.connect(
            self._on_item_clicked
        )

        layout.addWidget(
            self.list_widget
        )

        self.setStyleSheet(
            """
            QFrame#cleanComboPopup {
                background: transparent;
            }

            QListWidget#cleanComboPopupList {
                color: #1d1d1f;
                background: #ffffff;

                border: 1px solid #d2d2d7;
                border-radius: 10px;

                padding: 4px;
                outline: none;

                font-size: 13px;
                font-weight: 650;
            }

            QListWidget#cleanComboPopupList::item {
                min-height: 30px;

                padding-left: 8px;
                padding-right: 8px;

                border: none;
                border-radius: 6px;

                color: #1d1d1f;
                background: transparent;
            }

            QListWidget#cleanComboPopupList::item:hover {
                background: #f5f7fa;
            }

            QListWidget#cleanComboPopupList::item:selected {
                color: #1d1d1f;
                background: #eaf3ff;
            }

            QScrollBar:vertical {
                background: transparent;
                width: 8px;
                margin: 5px 2px 5px 0;
            }

            QScrollBar::handle:vertical {
                background: #c7c7cc;
                border-radius: 4px;
                min-height: 28px;
            }

            QScrollBar::handle:vertical:hover {
                background: #aeaeb2;
            }

            QScrollBar::add-line:vertical,
            QScrollBar::sub-line:vertical {
                height: 0px;
            }

            QScrollBar::add-page:vertical,
            QScrollBar::sub-page:vertical {
                background: transparent;
            }
            """
        )

    def populate(self) -> None:
        self.list_widget.clear()

        for index in range(
            self.combo.count()
        ):
            item = QListWidgetItem(
                self.combo.itemText(index)
            )
            item.setData(
                Qt.ItemDataRole.UserRole,
                index,
            )

            self.list_widget.addItem(
                item
            )

        current_index = (
            self.combo.currentIndex()
        )

        if (
            0 <= current_index
            < self.list_widget.count()
        ):
            self.list_widget.setCurrentRow(
                current_index
            )

    def _on_item_clicked(
        self,
        item: QListWidgetItem,
    ) -> None:
        index = item.data(
            Qt.ItemDataRole.UserRole
        )

        if index is not None:
            self.combo.setCurrentIndex(
                int(index)
            )

        self.close()


class CleanComboBox(QComboBox):
    def __init__(
        self,
        parent=None,
    ) -> None:
        super().__init__(parent)

        self._popup: _ComboPopup | None = None

    def showPopup(self) -> None:
        if self._popup is None:
            self._popup = _ComboPopup(
                self
            )

        self._popup.populate()

        popup_width = self.width()

        row_height = (
            self._popup.list_widget
            .sizeHintForRow(0)
        )

        if row_height <= 0:
            row_height = 34

        visible_rows = min(
            self.count(),
            7,
        )

        popup_height = (
            row_height * visible_rows
            + 10
        )

        self._popup.setFixedSize(
            popup_width,
            popup_height,
        )

        global_pos = self.mapToGlobal(
            QPoint(
                0,
                self.height() + 3,
            )
        )

        self._popup.move(
            global_pos
        )
        self._popup.show()
        self._popup.raise_()

        self._popup.list_widget.setFocus(
            Qt.FocusReason.PopupFocusReason
        )

    def hidePopup(self) -> None:
        if self._popup is not None:
            self._popup.close()

    def paintEvent(self, event) -> None:
        super().paintEvent(event)

        painter = QPainter(self)

        try:
            painter.setRenderHint(
                QPainter.RenderHint.Antialiasing
            )

            pen = QPen(
                QColor("#7a7a80")
            )
            pen.setWidthF(1.7)
            pen.setCapStyle(
                Qt.PenCapStyle.RoundCap
            )
            pen.setJoinStyle(
                Qt.PenJoinStyle.RoundJoin
            )

            painter.setPen(pen)

            x = self.width() - 17.0
            y = self.height() / 2.0

            painter.drawLine(
                QPointF(
                    x - 4.0,
                    y - 2.0,
                ),
                QPointF(
                    x,
                    y + 2.0,
                ),
            )

            painter.drawLine(
                QPointF(
                    x,
                    y + 2.0,
                ),
                QPointF(
                    x + 4.0,
                    y - 2.0,
                ),
            )

        finally:
            painter.end()
