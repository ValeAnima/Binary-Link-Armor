from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from wireguard_gui.main_window import MainWindow


MAIN_WINDOW_STYLESHEET = """
QWidget#root {
    background: #f5f5f7;
}

QWidget#transparentWidget {
    background: transparent;
}

QMainWindow,
QWidget {
    color: #1d1d1f;
    font-family: "Poppins", "Noto Sans", sans-serif;
    font-size: 14px;
}

QLabel {
    background: transparent;
}

QLabel#appTitle {
    color: #1d1d1f;
    font-size: 27px;
    font-weight: 750;
}

QLabel#appSubtitle {
    color: #86868b;
    font-size: 12px;
}

QLabel#globalStatus {
    color: #515154;
    font-size: 13px;
    background: #ffffff;
    border: 1px solid #d9d9df;
    border-radius: 15px;
    padding: 7px 13px;
}

QFrame#sidebar,
QFrame#detailsPanel {
    background: #ffffff;
    border: 1px solid #dedee3;
    border-radius: 16px;
}

QLabel#sectionHeading {
    color: #86868b;
    font-size: 11px;
    font-weight: 750;
    letter-spacing: 1px;
}

QLabel#connectionStatus {
    color: #86868b;
    font-size: 13px;
    font-weight: 750;
}

QLabel#selectedTunnelName {
    color: #1d1d1f;
    font-size: 30px;
    font-weight: 750;
}

QLabel#statusDescription {
    color: #6e6e73;
    font-size: 13px;
}

QLabel#peersCount {
    color: #86868b;
    font-size: 12px;
}

QLabel#emptyState {
    color: #86868b;
    background: #fafafa;
    border: 1px dashed #d2d2d7;
    border-radius: 13px;
    padding: 30px;
    font-size: 14px;
}

QLabel#errorLabel {
    color: #d70015;
}

QScrollArea#tunnelsScroll,
QScrollArea#peersScroll {
    background: transparent;
    border: none;
}

QScrollArea QWidget {
    background: transparent;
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
    border-color: #0068d1;
}

QComboBox#languageSelector {
    min-height: 38px;
    color: #1d1d1f;
    background: #f2f2f7;
    border: 1px solid #d2d2d7;
    border-radius: 9px;
    padding: 0 30px 0 12px;
    font-size: 13px;
    font-weight: 650;
}

QComboBox#languageSelector:hover {
    background: #e9e9ee;
    border-color: #c5c5ca;
}

QComboBox#languageSelector:focus {
    background: #ffffff;
    border: 1px solid #0071e3;
}

QComboBox#languageSelector::drop-down {
    width: 28px;
    border: none;
    background: transparent;
}

QComboBoxPrivateContainer {
    border: none;
}

QComboBox#languageSelector QAbstractItemView {
    color: #1d1d1f;
    background: #ffffff;
    border: 1px solid #d2d2d7;
    border-radius: 8px;
    padding: 4px;
    outline: none;
    selection-color: #1d1d1f;
    selection-background-color: #eaf3ff;
}

QComboBox#languageSelector QAbstractItemView:focus {
    outline: none;
    border: 1px solid #d2d2d7;
}

QComboBox#languageSelector QAbstractItemView::item {
    min-height: 30px;
    padding: 2px 8px;
    border: none;
    border-radius: 6px;
}

QComboBox#languageSelector QAbstractItemView::item:selected {
    color: #1d1d1f;
    background: #eaf3ff;
    border: none;
    outline: none;
}

QComboBox#languageSelector QAbstractItemView::item:hover {
    color: #1d1d1f;
    background: #f5f7fa;
    border: none;
}

QPushButton:disabled {
    color: #a1a1a6;
    background: #ededf0;
    border-color: #dedee3;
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


class MainWindowStyleMixin:
    def apply_style(
        self: MainWindow,
    ) -> None:
        self.setStyleSheet(
            MAIN_WINDOW_STYLESHEET
        )
