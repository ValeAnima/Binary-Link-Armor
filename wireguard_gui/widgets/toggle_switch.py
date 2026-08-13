from __future__ import annotations

from PySide6.QtCore import (
    Property,
    QEasingCurve,
    QPropertyAnimation,
    QRectF,
    QSize,
    Qt,
)
from PySide6.QtGui import (
    QColor,
    QMouseEvent,
    QPainter,
)
from PySide6.QtWidgets import QCheckBox, QWidget


class ToggleSwitch(QCheckBox):
    def __init__(
        self,
        text: str = "",
        parent: QWidget | None = None,
    ) -> None:
        super().__init__(text, parent)

        self._position = 1.0 if self.isChecked() else 0.0

        self._animation = QPropertyAnimation(
            self,
            b"position",
            self,
        )
        self._animation.setDuration(150)
        self._animation.setEasingCurve(
            QEasingCurve.Type.OutCubic
        )

        self.toggled.connect(
            self._animate_toggle
        )

        self.setCursor(
            Qt.CursorShape.PointingHandCursor
        )
        self.setMinimumHeight(28)

    def sizeHint(self) -> QSize:
        base = super().sizeHint()
        return QSize(
            max(base.width() + 34, 210),
            max(base.height(), 28),
        )

    def get_position(self) -> float:
        return self._position

    def set_position(self, value: float) -> None:
        self._position = value
        self.update()

    position = Property(
        float,
        get_position,
        set_position,
    )

    def _animate_toggle(
        self,
        checked: bool,
    ) -> None:
        self._animation.stop()
        self._animation.setStartValue(
            self._position
        )
        self._animation.setEndValue(
            1.0 if checked else 0.0
        )
        self._animation.start()

    def hitButton(
        self,
        pos,
    ) -> bool:
        return self.rect().contains(pos)

    def mouseReleaseEvent(
        self,
        event: QMouseEvent,
    ) -> None:
        super().mouseReleaseEvent(event)

    def paintEvent(self, event) -> None:
        painter = QPainter(self)
        painter.setRenderHint(
            QPainter.RenderHint.Antialiasing
        )

        switch_width = 40.0
        switch_height = 24.0
        margin = 2.0

        top = (
            self.height() - switch_height
        ) / 2.0

        track = QRectF(
            0.0,
            top,
            switch_width,
            switch_height,
        )

        if self.isChecked():
            track_color = QColor("#0071e3")
        else:
            track_color = QColor("#d1d1d6")

        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(track_color)
        painter.drawRoundedRect(
            track,
            switch_height / 2.0,
            switch_height / 2.0,
        )

        knob_size = switch_height - 2 * margin

        knob_x = (
            margin
            + self._position
            * (
                switch_width
                - knob_size
                - 2 * margin
            )
        )

        knob = QRectF(
            knob_x,
            top + margin,
            knob_size,
            knob_size,
        )

        painter.setBrush(QColor("#ffffff"))
        painter.drawEllipse(knob)

        text_rect = QRectF(
            switch_width + 10,
            0,
            self.width() - switch_width - 10,
            self.height(),
        )

        painter.setPen(QColor("#1d1d1f"))

        font = painter.font()
        font.setBold(True)
        painter.setFont(font)

        painter.drawText(
            text_rect,
            Qt.AlignmentFlag.AlignVCenter
            | Qt.AlignmentFlag.AlignLeft,
            self.text(),
        )
