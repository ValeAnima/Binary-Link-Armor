from __future__ import annotations


class AppError(RuntimeError):
    def __init__(
        self,
        message_key: str,
        *,
        message_params: dict[str, object] | None = None,
        detail: str = "",
    ) -> None:
        self.message_key = message_key
        self.message_params = message_params or {}
        self.detail = detail
        super().__init__(message_key)
