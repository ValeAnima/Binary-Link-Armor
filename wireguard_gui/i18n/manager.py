from __future__ import annotations

from PySide6.QtCore import QSettings

from wireguard_gui.i18n.en import STRINGS as EN
from wireguard_gui.i18n.el import STRINGS as EL
from wireguard_gui.i18n.it import STRINGS as IT
from wireguard_gui.i18n.uk import STRINGS as UK
from wireguard_gui.i18n.tr import STRINGS as TR
from wireguard_gui.i18n.fi import STRINGS as FI
from wireguard_gui.i18n.no import STRINGS as NO
from wireguard_gui.i18n.da import STRINGS as DA
from wireguard_gui.i18n.sv import STRINGS as SV
from wireguard_gui.i18n.sl import STRINGS as SL
from wireguard_gui.i18n.hr import STRINGS as HR
from wireguard_gui.i18n.bg import STRINGS as BG
from wireguard_gui.i18n.hu import STRINGS as HU
from wireguard_gui.i18n.nl import STRINGS as NL
from wireguard_gui.i18n.cs import STRINGS as CS
from wireguard_gui.i18n.de import STRINGS as DE
from wireguard_gui.i18n.es import STRINGS as ES
from wireguard_gui.i18n.fr import STRINGS as FR
from wireguard_gui.i18n.pt import STRINGS as PT
from wireguard_gui.i18n.ro import STRINGS as RO
from wireguard_gui.i18n.sk import STRINGS as SK
from wireguard_gui.i18n.pl import STRINGS as PL


LANGUAGES = {
    "da": {
        "name": "Dansk",
        "strings": DA,
    },
    "de": {
        "name": "Deutsch",
        "strings": DE,
    },
    "en": {
        "name": "English",
        "strings": EN,
    },
    "es": {
        "name": "Español",
        "strings": ES,
    },
    "fr": {
        "name": "Français",
        "strings": FR,
    },
    "hr": {
        "name": "Hrvatski",
        "strings": HR,
    },
    "it": {
        "name": "Italiano",
        "strings": IT,
    },
    "hu": {
        "name": "Magyar",
        "strings": HU,
    },
    "nl": {
        "name": "Nederlands",
        "strings": NL,
    },
    "no": {
        "name": "Norsk",
        "strings": NO,
    },
    "pl": {
        "name": "Polski",
        "strings": PL,
    },
    "pt": {
        "name": "Português",
        "strings": PT,
    },
    "ro": {
        "name": "Română",
        "strings": RO,
    },
    "sk": {
        "name": "Slovenčina",
        "strings": SK,
    },
    "sl": {
        "name": "Slovenščina",
        "strings": SL,
    },
    "fi": {
        "name": "Suomi",
        "strings": FI,
    },
    "sv": {
        "name": "Svenska",
        "strings": SV,
    },
    "tr": {
        "name": "Türkçe",
        "strings": TR,
    },
    "cs": {
        "name": "Čeština",
        "strings": CS,
    },
    "el": {
        "name": "Ελληνικά",
        "strings": EL,
    },
    "bg": {
        "name": "Български",
        "strings": BG,
    },
    "uk": {
        "name": "Українська",
        "strings": UK,
    },
}

DEFAULT_LANGUAGE = "en"
FALLBACK_LANGUAGE = "en"

_current_language = DEFAULT_LANGUAGE


def load_language() -> str:
    global _current_language

    settings = QSettings(
        "Vale",
        "Binary Link Armor",
    )

    language = settings.value(
        "language",
        DEFAULT_LANGUAGE,
        type=str,
    )

    if language not in LANGUAGES:
        language = DEFAULT_LANGUAGE

    _current_language = language
    return language


def set_language(language: str) -> None:
    global _current_language

    if language not in LANGUAGES:
        raise ValueError(
            f"Unsupported language: {language}"
        )

    _current_language = language

    settings = QSettings(
        "Vale",
        "Binary Link Armor",
    )
    settings.setValue(
        "language",
        language,
    )


def get_language() -> str:
    return _current_language


def tr(key: str, **kwargs) -> str:
    current = LANGUAGES[
        _current_language
    ]["strings"]

    fallback = LANGUAGES[
        FALLBACK_LANGUAGE
    ]["strings"]

    text = current.get(
        key,
        fallback.get(key, key),
    )

    if kwargs:
        return text.format(**kwargs)

    return text
