from __future__ import annotations

from PySide6.QtCore import Qt
from PySide6.QtGui import (
    QCloseEvent,
    QFont,
    QKeySequence,
    QShortcut,
)
from PySide6.QtWidgets import (
    QDialog,
    QHBoxLayout,
    QLabel,
    QMessageBox,
    QPlainTextEdit,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

from wireguard_gui.config import (
    ConfigParseError,
    ValidationSeverity,
    parse_config,
    validate_config,
)

from wireguard_gui.i18n import tr


class ConfigEditorDialog(QDialog):
    def __init__(
        self,
        tunnel_name: str,
        config_text: str,
        parent: QWidget | None = None,
    ) -> None:
        super().__init__(parent)

        self.tunnel_name = tunnel_name
        self.original_text = config_text
        self._accepted_content: str | None = None
        self._loading = True

        self.setWindowTitle(
            tr("config_editor.window_title", tunnel=tunnel_name)
        )
        self.resize(840, 700)
        self.setMinimumSize(680, 520)
        self.setModal(True)

        self.build_ui()
        self.apply_style()

        self.editor.setPlainText(config_text)
        self.editor.document().setModified(False)

        self._loading = False
        self.validate_current_content()

    @property
    def accepted_content(self) -> str | None:
        return self._accepted_content

    def build_ui(self) -> None:
        layout = QVBoxLayout(self)
        layout.setContentsMargins(
            22,
            20,
            22,
            20,
        )
        layout.setSpacing(14)

        header_layout = QVBoxLayout()
        header_layout.setSpacing(3)

        title = QLabel(
            tr("config_editor.title", tunnel=self.tunnel_name)
        )
        title.setObjectName("editorTitle")

        description = QLabel(
            tr("config_editor.description")
        )
        description.setObjectName(
            "editorDescription"
        )
        description.setWordWrap(True)

        header_layout.addWidget(title)
        header_layout.addWidget(description)

        layout.addLayout(header_layout)

        self.editor = QPlainTextEdit()
        self.editor.setObjectName("configTextEditor")
        self.editor.setLineWrapMode(
            QPlainTextEdit.LineWrapMode.NoWrap
        )
        self.editor.setTabStopDistance(32)

        editor_font = QFont("Monospace")
        editor_font.setStyleHint(
            QFont.StyleHint.Monospace
        )
        editor_font.setPointSize(11)

        self.editor.setFont(editor_font)
        self.editor.textChanged.connect(
            self.on_text_changed
        )

        layout.addWidget(self.editor, 1)

        status_layout = QHBoxLayout()

        self.validation_status = QLabel(
            tr("config_editor.checking")
        )
        self.validation_status.setObjectName(
            "validationStatus"
        )
        self.validation_status.setWordWrap(True)

        self.modified_status = QLabel("")
        self.modified_status.setObjectName(
            "modifiedStatus"
        )

        status_layout.addWidget(
            self.validation_status,
            1,
        )
        status_layout.addWidget(
            self.modified_status,
        )

        layout.addLayout(status_layout)

        actions_layout = QHBoxLayout()

        self.validate_button = QPushButton(
            tr("config_editor.validate")
        )
        self.validate_button.setObjectName(
            "secondaryButton"
        )
        self.validate_button.clicked.connect(
            self.validate_current_content
        )

        self.cancel_button = QPushButton(
            tr("config_editor.cancel")
        )
        self.cancel_button.setObjectName(
            "secondaryButton"
        )
        self.cancel_button.clicked.connect(
            self.reject
        )

        self.save_button = QPushButton(
            tr("config_editor.save")
        )
        self.save_button.setObjectName(
            "primaryButton"
        )
        self.save_button.clicked.connect(
            self.accept_if_valid
        )

        actions_layout.addWidget(
            self.validate_button
        )
        actions_layout.addStretch()
        actions_layout.addWidget(
            self.cancel_button
        )
        actions_layout.addWidget(
            self.save_button
        )

        layout.addLayout(actions_layout)

        save_shortcut = QShortcut(
            QKeySequence.StandardKey.Save,
            self,
        )
        save_shortcut.activated.connect(
            self.accept_if_valid
        )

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

            QLabel#editorTitle {
                color: #1d1d1f;
                font-size: 23px;
                font-weight: 750;
            }

            QLabel#editorDescription {
                color: #6e6e73;
                font-size: 12px;
            }

            QLabel#validationStatus {
                color: #86868b;
                font-size: 12px;
            }

            QLabel#modifiedStatus {
                color: #b05a00;
                font-size: 12px;
                font-weight: 700;
            }

            QPlainTextEdit#configTextEditor {
                color: #1d1d1f;
                background: #ffffff;
                border: 1px solid #d2d2d7;
                border-radius: 11px;
                padding: 12px;
                selection-color: #1d1d1f;
                selection-background-color: #b9d9ff;
            }

            QPlainTextEdit#configTextEditor:focus {
                border: 1px solid #0071e3;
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
            """
        )

    def current_content(self) -> str:
        return self.editor.toPlainText()

    def on_text_changed(self) -> None:
        if self._loading:
            return

        is_modified = (
            self.current_content()
            != self.original_text
        )

        self.editor.document().setModified(
            is_modified
        )

        self.modified_status.setText(
            tr("config_editor.unsaved")
            if is_modified
            else ""
        )

        self.validation_status.setText(
            tr("config_editor.changed")
        )
        self.validation_status.setStyleSheet(
            "color: #86868b;"
        )

    def validate_current_content(self) -> bool:
        content = self.current_content()

        try:
            config = parse_config(
                content,
                name=self.tunnel_name,
            )
        except ConfigParseError as exc:
            message = tr(
                exc.message_key,
                **exc.message_params,
            )

            if exc.line_number is not None:
                message = tr(
                    "parser.line_error",
                    line=exc.line_number,
                    message=message,
                )

            self.validation_status.setText(
                message
            )
            self.validation_status.setStyleSheet(
                "color: #d70015;"
            )
            self.save_button.setEnabled(False)
            return False

        issues = validate_config(config)

        errors = [
            issue
            for issue in issues
            if (
                issue.severity
                is ValidationSeverity.ERROR
            )
        ]

        warnings = [
            issue
            for issue in issues
            if (
                issue.severity
                is ValidationSeverity.WARNING
            )
        ]

        if errors:
            first_error = errors[0]

            suffix = ""

            if len(errors) > 1:
                suffix = (
                    tr(
                "config_editor.more",
                count=len(errors) - 1,
            )
                )

            self.validation_status.setText(
                tr(
                first_error.message_key,
                **first_error.message_params,
            ) + suffix
            )
            self.validation_status.setStyleSheet(
                "color: #d70015;"
            )
            self.save_button.setEnabled(False)
            return False

        self.save_button.setEnabled(True)

        if warnings:
            first_warning = warnings[0]

            suffix = ""

            if len(warnings) > 1:
                suffix = (
                    tr(
                "config_editor.more",
                count=len(warnings) - 1,
            )
                )

            self.validation_status.setText(
                tr(
                    "config_editor.valid_warning",
                    message=tr(
                    first_warning.message_key,
                    **first_warning.message_params,
                ),
                    suffix=suffix,
                )
            )
            self.validation_status.setStyleSheet(
                "color: #b05a00;"
            )
        else:
            self.validation_status.setText(
                tr("config_editor.valid")
            )
            self.validation_status.setStyleSheet(
                "color: #248a3d;"
            )

        return True

    def accept_if_valid(self) -> None:
        if not self.validate_current_content():
            QMessageBox.warning(
                self,
                tr("config_editor.invalid_title"),
                tr("config_editor.invalid_body"),
            )
            return

        self._accepted_content = (
            self.current_content()
        )

        self.accept()

    def reject(self) -> None:
        if not self.confirm_discard_changes():
            return

        super().reject()

    def closeEvent(
        self,
        event: QCloseEvent,
    ) -> None:
        if self.confirm_discard_changes():
            event.accept()
        else:
            event.ignore()

    def confirm_discard_changes(self) -> bool:
        if not self.editor.document().isModified():
            return True

        box = QMessageBox(self)
        box.setWindowTitle(
            tr("config_editor.discard_title")
        )
        box.setText(
            tr("config_editor.discard_body")
        )
        box.setIcon(
            QMessageBox.Icon.Question
        )

        discard_button = box.addButton(
            tr("config_editor.discard"),
            QMessageBox.ButtonRole.DestructiveRole,
        )
        cancel_button = box.addButton(
            tr("config_editor.keep_editing"),
            QMessageBox.ButtonRole.RejectRole,
        )

        box.setDefaultButton(cancel_button)
        box.exec()

        return (
            box.clickedButton()
            is discard_button
        )
