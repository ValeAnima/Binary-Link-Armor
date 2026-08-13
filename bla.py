from __future__ import annotations

import sys
from pathlib import Path

from PySide6.QtCore import Qt
from PySide6.QtGui import QFont, QIcon
from PySide6.QtWidgets import QApplication

from wireguard_gui.main_window import MainWindow
from wireguard_gui.i18n import load_language


def main() -> int:
    QApplication.setAttribute(
        Qt.ApplicationAttribute.AA_DontShowIconsInMenus,
        True,
    )

    app = QApplication(sys.argv)

    app.setApplicationName("Binary Link Armor")
    app.setOrganizationName("Vale")

    app.setStyleSheet(
        """
        QMessageBox,
        QInputDialog {
            background: #f5f5f7;
            color: #1d1d1f;
            font-family: "Poppins", "Noto Sans", sans-serif;
            font-size: 14px;
        }

        QMessageBox QLabel,
        QInputDialog QLabel {
            color: #1d1d1f;
            background: transparent;
        }

        QMessageBox QPushButton,
        QInputDialog QPushButton {
            min-width: 82px;
            min-height: 34px;
            color: #1d1d1f;
            background: #f2f2f7;
            border: 1px solid #d2d2d7;
            border-radius: 8px;
            padding: 0 14px;
            font-weight: 700;
        }

        QMessageBox QPushButton:hover,
        QInputDialog QPushButton:hover {
            background: #e9e9ee;
            border-color: #c5c5ca;
        }

        QMessageBox QPushButton:pressed,
        QInputDialog QPushButton:pressed {
            background: #dedee3;
        }

        QMessageBox QPushButton:default,
        QInputDialog QPushButton:default {
            color: #ffffff;
            background: #0071e3;
            border-color: #0071e3;
        }

        QMessageBox QPushButton:default:hover,
        QInputDialog QPushButton:default:hover {
            background: #0077ed;
            border-color: #0077ed;
        }

        QInputDialog QLineEdit {
            min-height: 38px;
            color: #1d1d1f;
            background: #ffffff;
            border: 1px solid #d2d2d7;
            border-radius: 9px;
            padding: 0 10px;
            selection-background-color: #b9d9ff;
        }

        QInputDialog QLineEdit:focus {
            border: 1px solid #0071e3;
        }

        QMenu {
            color: #1d1d1f;
            background: #ffffff;
            border: 1px solid #d2d2d7;
            border-radius: 8px;
            padding: 6px;
            font-family: "Poppins", "Noto Sans", sans-serif;
            font-size: 13px;
        }

        QMenu::item {
            min-height: 28px;
            padding: 4px 18px 4px 12px;
            border-radius: 6px;
        }

        QMenu::item:selected {
            color: #1d1d1f;
            background: #eaf3ff;
        }

        QMenu::item:disabled {
            color: #a1a1a6;
        }

        QMenu::separator {
            height: 1px;
            background: #e5e5ea;
            margin: 5px 8px;
        }

        QMenu::icon {
            width: 0px;
        }
        """
    )

    project_dir = Path(__file__).resolve().parent
    icon_path = project_dir / "assets" / "binary-link-armor.png"

    if icon_path.is_file():
        app.setWindowIcon(
            QIcon(str(icon_path))
        )

    font = QFont("Poppins")
    font.setPointSize(10)
    font.setWeight(QFont.Weight.Normal)
    app.setFont(font)

    load_language()

    window = MainWindow()
    window.show()

    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())
