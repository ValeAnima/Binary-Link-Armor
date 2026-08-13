from __future__ import annotations

from PySide6.QtCore import Qt
from PySide6.QtGui import QGuiApplication, QKeySequence
from PySide6.QtWidgets import (
    QLineEdit,
    QMenu,
    QWidget,
)

from wireguard_gui.i18n import tr


MENU_STYLE = """
QMenu {
    color: #1d1d1f;
    background: #ffffff;
    border: 1px solid #d2d2d7;
    border-radius: 9px;
    padding: 6px;
    font-family: "Poppins", "Noto Sans", sans-serif;
    font-size: 13px;
}

QMenu::item {
    color: #1d1d1f;
    min-height: 28px;
    padding: 4px 22px 4px 12px;
    margin: 1px 0;
    border-radius: 6px;
    background: transparent;
}

QMenu::item:selected {
    color: #1d1d1f;
    background: #eaf3ff;
}

QMenu::item:disabled {
    color: #aeaeb2;
    background: transparent;
}

QMenu::separator {
    height: 1px;
    background: #e5e5ea;
    margin: 5px 8px;
}
"""


class CleanLineEdit(QLineEdit):
    def __init__(
        self,
        parent: QWidget | None = None,
    ) -> None:
        super().__init__(parent)

        self.setContextMenuPolicy(
            Qt.ContextMenuPolicy.CustomContextMenu
        )

        self.customContextMenuRequested.connect(
            self._show_clean_context_menu
        )

    def _show_clean_context_menu(
        self,
        pos,
    ) -> None:
        menu = QMenu(self)
        menu.setStyleSheet(MENU_STYLE)

        undo_action = menu.addAction(tr("context.undo"))
        undo_action.setShortcut(
            QKeySequence.StandardKey.Undo
        )
        undo_action.setEnabled(
            self.isUndoAvailable()
        )
        undo_action.triggered.connect(self.undo)

        redo_action = menu.addAction(tr("context.redo"))
        redo_action.setShortcut(
            QKeySequence.StandardKey.Redo
        )
        redo_action.setEnabled(
            self.isRedoAvailable()
        )
        redo_action.triggered.connect(self.redo)

        menu.addSeparator()

        cut_action = menu.addAction(tr("context.cut"))
        cut_action.setShortcut(
            QKeySequence.StandardKey.Cut
        )
        cut_action.setEnabled(
            self.hasSelectedText()
            and not self.isReadOnly()
        )
        cut_action.triggered.connect(self.cut)

        copy_action = menu.addAction(tr("context.copy"))
        copy_action.setShortcut(
            QKeySequence.StandardKey.Copy
        )
        copy_action.setEnabled(
            self.hasSelectedText()
        )
        copy_action.triggered.connect(self.copy)

        clipboard = QGuiApplication.clipboard()

        paste_action = menu.addAction(tr("context.paste"))
        paste_action.setShortcut(
            QKeySequence.StandardKey.Paste
        )
        paste_action.setEnabled(
            not self.isReadOnly()
            and clipboard.mimeData().hasText()
        )
        paste_action.triggered.connect(self.paste)

        delete_action = menu.addAction(tr("context.delete"))
        delete_action.setEnabled(
            self.hasSelectedText()
            and not self.isReadOnly()
        )
        delete_action.triggered.connect(
            self._delete_selection
        )

        menu.addSeparator()

        select_all_action = menu.addAction(
            tr("context.select_all")
        )
        select_all_action.setShortcut(
            QKeySequence.StandardKey.SelectAll
        )
        select_all_action.setEnabled(
            bool(self.text())
        )
        select_all_action.triggered.connect(
            self.selectAll
        )

        menu.exec(
            self.mapToGlobal(pos)
        )

    def _delete_selection(self) -> None:
        if not self.hasSelectedText():
            return

        start = self.selectionStart()

        if start < 0:
            return

        text = self.text()
        length = len(self.selectedText())

        self.setText(
            text[:start]
            + text[start + length:]
        )

        self.setCursorPosition(start)
