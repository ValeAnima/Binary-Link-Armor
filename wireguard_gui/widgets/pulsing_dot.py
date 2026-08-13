from __future__ import annotations

from PySide6.QtCore import (
    Property,
    QEasingCurve,
    QPropertyAnimation,
    QRectF,
    Qt,
)
from PySide6.QtGui import QColor, QPainter
from PySide6.QtWidgets import QWidget


class PulsingDot(QWidget):
    def __init__(
        self,
        parent: QWidget | None = None,
    ) -> None:
        super().__init__(parent)

        self.setFixedSize(14, 14)

        self._dot_size = 10.0
        self._color = QColor("#30b566")

        self.animation = QPropertyAnimation(
            self,
            b"dotSize",
            self,
        )
        self.animation.setDuration(2600)
        self.animation.setStartValue(10.0)
        self.animation.setKeyValueAt(
            0.5,
            5.5,
        )
        self.animation.setEndValue(10.0)
        self.animation.setEasingCurve(
            QEasingCurve.Type.InOutSine
        )
        self.animation.setLoopCount(-1)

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

    def start_pulse(self) -> None:
        if (
            self.animation.state()
            != QPropertyAnimation.State.Running
        ):
            self.animation.start()

    def stop_pulse(self) -> None:
        self.animation.stop()
        self.set_dot_size(10.0)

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
