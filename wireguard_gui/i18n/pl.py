STRINGS = {
    "language.name": "Polski",

    "app.subtitle": "Bezpieczne zarządzanie tunelami",
    "app.checking": "Sprawdzanie…",
    "global.no_active_tunnels": "○ Brak aktywnych tuneli",

    "sidebar.tunnels": "TUNELE",
    "sidebar.add_tunnel": "+ Dodaj tunel",
    "sidebar.refresh": "Odśwież",

    "tunnel.active": "● INTERFEJS AKTYWNY",
    "tunnel.active_description": "Interfejs WireGuard jest aktywny.",
    "tunnel.disconnected": "○ ROZŁĄCZONY",
    "tunnel.disconnected_description": "Tunel jest obecnie wyłączony.",
    "tunnel.select": "Wybierz tunel",
    "tunnel.select_help": "Wybierz tunel z listy po lewej stronie.",
    "tunnel.connect": "Połącz",
    "tunnel.disconnect": "Rozłącz",
    "tunnel.card_active": "Aktywny",
    "tunnel.card_disconnected": "Rozłączony",

    "tunnel.edit": "Edytuj konfigurację",
    "tunnel.delete": "Usuń tunel",

    "metric.address_title": "Adres",
    "metric.handshake_title": "Handshake",
    "metric.rx_title": "Pobrano",
    "metric.tx_title": "Wysłano",

    "metric.address": "Adres interfejsu",
    "metric.handshake": "Ostatnia aktywność peerów",
    "metric.rx": "Dane odebrane",
    "metric.tx": "Dane wysłane",

    "peer.heading": "PEERS",
    "peer.add_device": "+ Dodaj urządzenie",
    "peer.connect_hint": (
        "Połącz tunel, aby zobaczyć informacje o peerach."
    ),
}

STRINGS.update({
    "wizard.window_title": "Nowy tunel — {name}",
    "wizard.title": "Skonfiguruj nowy tunel",
    "wizard.description": (
        "Podaj podstawowe informacje. Binary Link Armor przygotuje "
        "konfigurację WireGuard za Ciebie."
    ),

    "wizard.interface.title": "To urządzenie",
    "wizard.interface.help": (
        "To adres, który to urządzenie będzie miało wewnątrz sieci VPN. "
        "Zwykle otrzymujesz go od administratora VPN lub z konfiguracji serwera."
    ),
    "wizard.address.title": "Adres tego urządzenia w VPN",
    "wizard.address.help": (
        "Nie jest to adres serwera VPN. To prywatny adres przypisany "
        "temu urządzeniu wewnątrz tunelu."
    ),

    "wizard.dns_mode.title": "Jakiego DNS używać?",
    "wizard.dns_mode.system": "Użyj DNS systemowego",
    "wizard.dns_mode.custom": "Użyj własnego DNS",
    "wizard.dns_mode.system_help": (
        "Najprostszy wybór. System zachowa swoje obecne ustawienia DNS."
    ),
    "wizard.dns_mode.custom_help": (
        "Tunel będzie używał wskazanego przez Ciebie serwera DNS."
    ),
    "wizard.dns.title": "Własny serwer DNS",
    "wizard.dns.help": (
        "Podaj adres serwera DNS używanego podczas pracy tunelu."
    ),

    "wizard.peer.title": "Druga strona połączenia",
    "wizard.peer.help": (
        "To serwer lub inne urządzenie WireGuard, "
        "z którym chcesz zestawić połączenie."
    ),
    "wizard.public_key.title": "Klucz publiczny serwera / drugiego urządzenia",
    "wizard.public_key.placeholder": "wklej 44-znakowy klucz WireGuard",
    "wizard.public_key.help": (
        "Potrzebujesz klucza publicznego urządzenia, z którym chcesz się "
        "połączyć. Zwykle otrzymasz go od administratora VPN lub znajdziesz "
        "w konfiguracji serwera."
    ),
    "wizard.endpoint.title": "Adres serwera",
    "wizard.endpoint.help": (
        "Podaj nazwę serwera lub jego adres IP oraz port WireGuard. "
        "Te informacje zwykle otrzymasz od administratora VPN."
    ),

    "wizard.routing.title": "Co ma przechodzić przez VPN?",
    "wizard.routing.remote": "Tylko wybrana sieć",
    "wizard.routing.full": "Cały ruch internetowy",
    "wizard.routing.custom": "Ustawienia własne",
    "wizard.routing.remote_help": (
        "Najczęstszy wybór. Internet działa normalnie, a przez VPN "
        "przechodzi tylko ruch do wskazanej sieci."
    ),
    "wizard.routing.full_help": (
        "Cały ruch IPv4 i IPv6 będzie wysyłany przez VPN."
    ),
    "wizard.routing.custom_help": "Tryb dla zaawansowanych użytkowników.",

    "wizard.allowed.title": "Sieć zdalna",
    "wizard.allowed.help": (
        "Podaj sieć dostępną po drugiej stronie tunelu."
    ),
    "wizard.allowed.custom_help": (
        "Wpisz jedną lub kilka sieci rozdzielonych przecinkami."
    ),

    "wizard.keepalive.title": "Pomagaj utrzymać połączenie za routerem/NAT",
    "wizard.keepalive.help": (
        "Zalecane dla laptopów, sieci domowych i urządzeń mobilnych. "
        "Binary Link Armor użyje wartości 25 sekund."
    ),

    "wizard.advanced": "Tryb zaawansowany",
    "wizard.cancel": "Anuluj",
    "wizard.create": "Utwórz tunel",

    "wizard.validation.public_key": (
        "Klucz publiczny musi być poprawnym 44-znakowym kluczem WireGuard."
    ),
    "wizard.validation.endpoint": (
        "Podaj adres wraz z portem, np. vpn.example.com:51820."
    ),
    "wizard.validation.allowed": (
        "Podaj poprawny adres lub sieć, np. 10.10.0.0/24."
    ),
    "wizard.validation.keepalive": (
        "Podaj liczbę sekund od 0 do 65535."
    ),

    "wizard.validation.public_key_ok": "Klucz publiczny wygląda poprawnie.",
    "wizard.validation.endpoint_ok": "Adres serwera wygląda poprawnie.",
    "wizard.validation.address_missing": (
        "Podaj adres tego urządzenia w VPN, np. 10.10.0.2/24."
    ),
    "wizard.validation.endpoint_missing": (
        "Podaj adres serwera wraz z portem, np. vpn.example.com:51820."
    ),
    "wizard.validation.network_missing": (
        "Podaj sieć dostępną przez VPN, np. 10.10.0.0/24."
    ),
    "wizard.validation.dns_missing": (
        "Podaj adres serwera DNS, np. 1.1.1.1."
    ),

    "wizard.status.errors": "Uzupełnij lub popraw zaznaczone pola.",
    "wizard.status.warnings": (
        "Konfiguracja może zostać utworzona, ale sprawdź ostrzeżenia."
    ),
    "wizard.status.ready": "Konfiguracja jest gotowa.",

    "wizard.advanced_title": "Nowy tunel — {name} — tryb zaawansowany",
})

STRINGS.update({
    "add_tunnel.title": "Dodaj tunel",
    "add_tunnel.prompt": "Nazwa nowego tunelu:",
    "add_tunnel.ok": "OK",
    "add_tunnel.cancel": "Anuluj",

    "wizard.address.placeholder": "np. 10.10.0.2/24",
    "wizard.dns.placeholder": "np. 1.1.1.1",
    "wizard.endpoint.placeholder": "np. vpn.example.com:51820",
    "wizard.allowed.placeholder": "np. 10.10.0.0/24",
    "wizard.allowed.custom_placeholder": (
        "np. 10.10.0.0/24, 172.16.0.0/16"
    ),
})

STRINGS.update({
    "device.window_title": "Dodaj urządzenie — {tunnel}",
    "device.title": "Dodaj urządzenie",
    "device.description": (
        "Utwórz nowego peera dla tunelu „{tunnel}”. Binary Link Armor "
        "wygeneruje klucze i konfigurację QR."
    ),

    "device.name.title": "Nazwa urządzenia",
    "device.name.placeholder": "np. client-device",
    "device.name.help": (
        "Ta nazwa będzie używana przez Binary Link Armor do identyfikacji urządzenia."
    ),

    "device.address.title": "Adres urządzenia w VPN",
    "device.address.placeholder": "np. 10.99.0.3/32",
    "device.address.help": (
        "Unikalny adres tego urządzenia wewnątrz tunelu WireGuard."
    ),

    "device.endpoint.title": "Endpoint serwera",
    "device.endpoint.placeholder": "np. 192.168.0.150:51820",
    "device.endpoint.help": (
        "Adres, pod którym urządzenie znajdzie ten tunel WireGuard."
    ),

    "device.routing.title": "Co ma przechodzić przez VPN?",
    "device.routing.remote": "Tylko sieć tego tunelu",
    "device.routing.full": "Cały ruch internetowy",
    "device.routing.custom": "Ustawienia własne",
    "device.routing.default_help": (
        "Najbezpieczniejszy wybór do dostępu do urządzeń w sieci VPN."
    ),
    "device.routing.remote_help": (
        "Przez VPN będzie przechodził tylko ruch do wskazanej sieci."
    ),
    "device.routing.full_help": (
        "Cały ruch IPv4 i IPv6 urządzenia będzie kierowany przez VPN."
    ),
    "device.routing.custom_help": (
        "Możesz podać kilka sieci rozdzielonych przecinkami."
    ),

    "device.allowed.title": "Sieci dostępne przez VPN",
    "device.allowed.placeholder": "np. 10.99.0.0/24",
    "device.allowed.help": (
        "Wpisz jedną lub kilka sieci rozdzielonych przecinkami."
    ),

    "device.dns.title": "DNS",
    "device.dns.system": "Bez zmiany DNS",
    "device.dns.custom": "Własny DNS",
    "device.dns_server.title": "Serwer DNS",
    "device.dns_server.placeholder": "np. 1.1.1.1",
    "device.dns_server.help": (
        "Opcjonalny DNS używany podczas połączenia przez ten tunel."
    ),

    "device.keepalive.title": "Pomagaj utrzymać połączenie za NAT",
    "device.keepalive.help": (
        "Zalecane dla iPhone, iPad, laptopów i urządzeń mobilnych. Wartość: 25 s."
    ),

    "device.cancel": "Anuluj",
    "device.create": "Utwórz urządzenie",

    "device.validation.name_missing": "Podaj nazwę urządzenia.",
    "device.validation.address_missing": "Podaj adres urządzenia w VPN.",
    "device.validation.address_invalid": "Adres urządzenia jest nieprawidłowy.",
    "device.validation.endpoint_missing": "Podaj endpoint serwera.",
    "device.validation.endpoint_port": "Endpoint musi zawierać port.",
    "device.validation.network_missing": "Podaj sieć dostępną przez VPN.",
    "device.validation.dns_missing": "Podaj adres serwera DNS.",
    "device.status.ready": "Konfiguracja urządzenia jest gotowa.",
})

STRINGS.update({
    "global.refreshing": "Odświeżanie…",
    "global.read_error": "Błąd odczytu WireGuard",

    "global.active_tunnels.one": "{count} tunel aktywny",
    "global.active_tunnels.other": "{count} tuneli aktywnych",

    "peer.active_empty": (
        "Tunel jest aktywny, ale nie zwrócił żadnych peerów."
    ),
    "peer.count.one": "{count} peer",
    "peer.count.other": "{count} peerów",
    "peer.no_tunnel_selected": "Brak wybranego tunelu.",
})

STRINGS.update({
    "config_editor.window_title": "Edytuj konfigurację — {tunnel}",
    "config_editor.title": "Konfiguracja: {tunnel}",
    "config_editor.description": (
        "Edytujesz bezpośrednią treść pliku WireGuard. "
        "Klucze prywatne są widoczne w tym oknie."
    ),
    "config_editor.checking": "Sprawdzanie konfiguracji…",
    "config_editor.validate": "Sprawdź",
    "config_editor.cancel": "Anuluj",
    "config_editor.save": "Zapisz",

    "config_editor.unsaved": "Niezapisane zmiany",
    "config_editor.changed": (
        "Konfiguracja została zmieniona — uruchom sprawdzanie."
    ),
    "config_editor.more": " (+{count} kolejnych)",

    "config_editor.valid_warning": (
        "Konfiguracja poprawna. Ostrzeżenie: {message}{suffix}"
    ),
    "config_editor.valid": "Konfiguracja jest poprawna.",

    "config_editor.invalid_title": "Nieprawidłowa konfiguracja",
    "config_editor.invalid_body": (
        "Konfiguracja zawiera błędy. "
        "Popraw je przed zapisaniem."
    ),

    "config_editor.discard_title": "Niezapisane zmiany",
    "config_editor.discard_body": (
        "Konfiguracja zawiera niezapisane zmiany.\n\n"
        "Czy na pewno chcesz je odrzucić?"
    ),
    "config_editor.discard": "Odrzuć",
    "config_editor.keep_editing": "Anuluj",
})

STRINGS.update({
    "qr.window_title": "Konfiguracja WireGuard",
    "qr.heading": "Zeskanuj kod w aplikacji WireGuard",
    "qr.help": (
        "Na iPadzie lub iPhonie otwórz WireGuard, wybierz "
        "„Add a Tunnel” → „Create from QR Code” i zeskanuj kod."
    ),
    "qr.warning": (
        "Ten kod zawiera klucz prywatny konfiguracji. "
        "Traktuj go jak hasło."
    ),
    "qr.done": "Gotowe",
})

STRINGS.update({
    "peer_card.show_qr": "Pokaż QR",
    "peer_card.export": 'Eksportuj konfigurację',
    "peer_card.edit_peer": 'Edytuj peer',
    "peer_card.copy_public_key": 'Kopiuj PublicKey',
    "peer_card.edit_peer_description": 'Edytuj parametry WireGuard tego peera.',
    "peer_card.peer_not_found": "Peer was not found in the tunnel configuration.",
    "peer_card.revoke": 'Cofnij dostęp',
    "peer_card.revoke_confirm": 'Czy na pewno cofnąć dostęp urządzeniu „{name}”?',
    "peer_card.rename": 'Zmień nazwę',
    "peer_card.rename_prompt": 'Nowa nazwa urządzenia:',
    "peer_card.endpoint": "ENDPOINT",
    "peer_card.allowed_ips": "DOZWOLONE IP",
    "peer_card.public_key": "KLUCZ PUBLICZNY",
    "peer_card.handshake": "HANDSHAKE",

    "peer_card.no_handshake": "Brak handshake",
    "peer_card.connected": "POŁĄCZONY",
    "peer_card.inactive": "NIEAKTYWNY",
    "peer_card.revoked": 'COFNIĘTY DOSTĘP',
    "peer_card.status_no_handshake": "BRAK HANDSHAKE",
    "peer_card.tunnel_disconnected": 'TUNEL ROZŁĄCZONY',

    "peer_card.seconds_ago": "{count} s temu",
    "peer_card.minutes_ago": "{count} min temu",
    "peer_card.hours_ago": "{count} godz. temu",
    "peer_card.days_ago": "{count} dni temu",

    "peer_card.rx": "RX",
    "peer_card.tx": "TX",
})

STRINGS.update({
    "editor.no_changes_title": "Brak zmian",
    "editor.no_changes_body": "Konfiguracja nie została zmieniona.",

    "editor.active_title": "Aktywny tunel",
    "editor.active_text": "Tunel „{tunnel}” jest aktywny.",
    "editor.active_info": (
        "Zmiana konfiguracji wymaga ponownego uruchomienia tunelu, "
        "aby zaczęła obowiązywać."
    ),
    "editor.save_only": "Zapisz bez restartu",
    "editor.save_restart": "Zapisz i uruchom ponownie",
    "editor.cancel": "Anuluj",

    "editor.restart_success_title": "Tunel uruchomiony ponownie",
    "editor.restart_success_body": (
        "Konfiguracja została zapisana i tunel został uruchomiony ponownie."
    ),
    "editor.previous_backup": (
        "\n\nKopia poprzedniej konfiguracji:\n{path}"
    ),

    "editor.restart_failed_title": "Restart tunelu nie powiódł się",
    "editor.restart_failed_body": (
        "Konfiguracja została zapisana, ale tunel nie uruchomił się ponownie."
    ),
    "editor.restore_previous": "Przywróć poprzednią konfigurację",
    "editor.close": "Zamknij",

    "editor.restore_failed_title": "Nie udało się przywrócić konfiguracji",

    "editor.restored_title": "Konfiguracja przywrócona",
    "editor.restored_body": "Poprzednia konfiguracja została przywrócona.",
    "editor.recovery_backup": (
        "\n\nKonfiguracja, którą właśnie cofnięto, również została "
        "zabezpieczona:\n{path}"
    ),
    "editor.retry_restart": (
        "\n\nCzy spróbować ponownie uruchomić tunel?"
    ),

    "editor.still_down_title": "Tunel nadal nie działa",
    "editor.still_down_body": (
        "Poprzednia konfiguracja została przywrócona, ale uruchomienie "
        "tunelu nadal się nie powiodło.\n\n{error}"
    ),
    "editor.restored_restarted_body": (
        "Poprzednia konfiguracja została przywrócona, "
        "a tunel został uruchomiony ponownie."
    ),

    "editor.saved_title": "Konfiguracja zapisana",
    "editor.saved_body": "Konfiguracja została zapisana.",
    "editor.backup_created": "\n\nUtworzono kopię zapasową:\n{path}",
    "editor.restart_pending": (
        "\n\nTunel nadal działa na poprzedniej konfiguracji. "
        "Zmiany zaczną obowiązywać po jego ponownym uruchomieniu."
    ),
})

STRINGS.update({
    "tunnel.disconnected_status": "○ ROZŁĄCZONY",
    "metric.handshake_title": "Handshake",
    "metric.handshake_description": "Ostatnia aktywność",
    "peer.section_title": "PEERS",
    "peer.connect_button": "Połącz",
    "peer.zero": "0 peerów",

    "context.undo": "Cofnij",
    "context.redo": "Ponów",
    "context.cut": "Wytnij",
    "context.copy": "Kopiuj",
    "context.paste": "Wklej",
    "context.delete": "Usuń",
    "context.select_all": "Zaznacz wszystko",
})

STRINGS.update({
    "actions.name_empty": "Nazwa tunelu nie może być pusta.",
    "actions.name_invalid": (
        "Nieprawidłowa nazwa tunelu.\n\n"
        "Dozwolone są wyłącznie litery, cyfry oraz znaki: _ . -\n"
        "Maksymalna długość: 15 znaków."
    ),
    "actions.name_exists": "Tunel „{name}” już istnieje.",

    "actions.created_title": "Tunel utworzony",
    "actions.created_body": "Utworzono tunel „{name}”.",

    "actions.device_add_failed_title": "Nie udało się dodać urządzenia",

    "actions.delete_title": "Usuń tunel",
    "actions.delete_active_body": (
        "Nie można usunąć aktywnego tunelu.\n\n"
        "Najpierw go rozłącz."
    ),
    "actions.delete_confirm_body": (
        "Czy na pewno chcesz usunąć tunel „{tunnel}”?\n\n"
        "Plik konfiguracji zostanie usunięty z /etc/wireguard."
    ),

    "actions.deleted_title": "Tunel usunięty",
    "actions.deleted_body": "Usunięto tunel „{tunnel}”.",
})

STRINGS.update({
    "validation.tunnel_name": (
        "Nazwa tunelu może zawierać wyłącznie litery, cyfry, kropkę, "
        "podkreślenie i myślnik oraz mieć od 1 do 15 znaków."
    ),
    "validation.interface_private_key_missing": (
        "Brak klucza prywatnego interfejsu."
    ),
    "validation.interface_private_key_invalid": (
        "Klucz prywatny nie jest poprawnym 32-bajtowym kluczem "
        "WireGuard Base64."
    ),
    "validation.interface_address_missing": (
        "Interfejs nie ma skonfigurowanego adresu IP."
    ),
    "validation.interface_address_invalid": (
        "Nieprawidłowy adres interfejsu: {address}"
    ),
    "validation.interface_dns_invalid": (
        "Nieprawidłowy serwer DNS: {dns}"
    ),
    "validation.interface_listen_port": (
        "ListenPort musi być liczbą od 1 do 65535."
    ),
    "validation.interface_mtu": (
        "MTU musi być liczbą z zakresu 576–65535."
    ),

    "validation.peer_public_key_missing": (
        "Peer {peer}: brak klucza publicznego."
    ),
    "validation.peer_public_key_invalid": (
        "Peer {peer}: klucz publiczny ma nieprawidłowy format."
    ),
    "validation.peer_preshared_key_invalid": (
        "Peer {peer}: klucz PresharedKey ma nieprawidłowy format."
    ),
    "validation.peer_allowed_missing": (
        "Peer {peer}: brak AllowedIPs."
    ),
    "validation.peer_allowed_invalid": (
        "Peer {peer}: nieprawidłowy AllowedIPs: {value}"
    ),
    "validation.peer_endpoint_invalid": (
        "Peer {peer}: endpoint powinien mieć format host:port "
        "lub [IPv6]:port."
    ),
    "validation.peer_keepalive_invalid": (
        "Peer {peer}: PersistentKeepalive musi być liczbą od 0 do 65535."
    ),

    "parser.interface_duplicate": (
        "Konfiguracja może zawierać tylko jedną sekcję [Interface]."
    ),
    "parser.interface_before_peer": (
        "Sekcja [Interface] musi występować przed sekcjami [Peer]."
    ),
    "parser.peer_before_interface": (
        "Sekcja [Peer] nie może występować przed sekcją [Interface]."
    ),
    "parser.unknown_section": (
        "Nieznana sekcja [{section}]."
    ),
    "parser.option_outside_section": (
        "Opcja znajduje się poza sekcją."
    ),
    "parser.interface_missing": (
        "Brak wymaganej sekcji [Interface]."
    ),
    "parser.section_header_invalid": (
        "Nieprawidłowy nagłówek sekcji."
    ),
    "parser.section_name_empty": (
        "Nazwa sekcji jest pusta."
    ),
    "parser.option_expected": (
        "Oczekiwano opcji w formacie Klucz = Wartość."
    ),
    "parser.option_name_empty": (
        "Nazwa opcji jest pusta."
    ),
    "parser.line_error": (
        "Linia {line}: {message}"
    ),
})

STRINGS.update({
    "validation.tunnel_name": (
        "Nazwa tunelu może zawierać wyłącznie litery, cyfry, kropkę, "
        "podkreślenie i myślnik oraz mieć od 1 do 15 znaków."
    ),
    "validation.interface_private_key_missing": (
        "Brak klucza prywatnego interfejsu."
    ),
    "validation.interface_private_key_invalid": (
        "Klucz prywatny nie jest poprawnym 32-bajtowym kluczem "
        "WireGuard Base64."
    ),
    "validation.interface_address_missing": (
        "Interfejs nie ma skonfigurowanego adresu IP."
    ),
    "validation.interface_address_invalid": (
        "Nieprawidłowy adres interfejsu: {address}"
    ),
    "validation.interface_dns_invalid": (
        "Nieprawidłowy serwer DNS: {dns}"
    ),
    "validation.interface_listen_port": (
        "ListenPort musi być liczbą od 1 do 65535."
    ),
    "validation.interface_mtu": (
        "MTU musi być liczbą z zakresu 576–65535."
    ),

    "validation.peer_public_key_missing": (
        "Peer {peer}: brak klucza publicznego."
    ),
    "validation.peer_public_key_invalid": (
        "Peer {peer}: klucz publiczny ma nieprawidłowy format."
    ),
    "validation.peer_preshared_key_invalid": (
        "Peer {peer}: klucz PresharedKey ma nieprawidłowy format."
    ),
    "validation.peer_allowed_missing": (
        "Peer {peer}: brak AllowedIPs."
    ),
    "validation.peer_allowed_invalid": (
        "Peer {peer}: nieprawidłowy AllowedIPs: {value}"
    ),
    "validation.peer_endpoint_invalid": (
        "Peer {peer}: endpoint powinien mieć format host:port "
        "lub [IPv6]:port."
    ),
    "validation.peer_keepalive_invalid": (
        "Peer {peer}: PersistentKeepalive musi być liczbą od 0 do 65535."
    ),

    "parser.interface_duplicate": (
        "Konfiguracja może zawierać tylko jedną sekcję [Interface]."
    ),
    "parser.interface_before_peer": (
        "Sekcja [Interface] musi występować przed sekcjami [Peer]."
    ),
    "parser.peer_before_interface": (
        "Sekcja [Peer] nie może występować przed sekcją [Interface]."
    ),
    "parser.unknown_section": (
        "Nieznana sekcja [{section}]."
    ),
    "parser.option_outside_section": (
        "Opcja znajduje się poza sekcją."
    ),
    "parser.interface_missing": (
        "Brak wymaganej sekcji [Interface]."
    ),
    "parser.section_header_invalid": (
        "Nieprawidłowy nagłówek sekcji."
    ),
    "parser.section_name_empty": (
        "Nazwa sekcji jest pusta."
    ),
    "parser.option_expected": (
        "Oczekiwano opcji w formacie Klucz = Wartość."
    ),
    "parser.option_name_empty": (
        "Nazwa opcji jest pusta."
    ),
    "parser.line_error": (
        "Linia {line}: {message}"
    ),
})

STRINGS.update({
    "backend.invalid_tunnel_name": "Nieprawidłowa nazwa tunelu.",
    "backend.timeout": "Autoryzacja lub operacja przekroczyła limit czasu.",
    "backend.pkexec_missing": "Nie znaleziono programu pkexec.",
    "backend.authorization_cancelled": "Autoryzacja została anulowana.",
    "backend.authorization_failed": "Nie udało się uzyskać autoryzacji.",
    "backend.helper_no_response": "Helper nie zwrócił odpowiedzi.",
    "backend.helper_invalid_json": "Helper zwrócił nieprawidłową odpowiedź.",
    "backend.helper_invalid_format": "Helper zwrócił odpowiedź w nieprawidłowym formacie.",
    "backend.operation_failed": "Operacja nie powiodła się.",
    "backend.invalid_tunnel_list": "Helper zwrócił nieprawidłową listę tuneli.",
    "backend.invalid_snapshot": "Helper zwrócił nieprawidłowy snapshot.",
    "backend.config_missing": "Helper nie zwrócił treści konfiguracji.",
    "backend.private_key_generate_failed": "Nie udało się wygenerować klucza prywatnego WireGuard.",
    "backend.genkey_failed": "Polecenie wg genkey zakończyło się błędem.",
    "backend.genkey_empty": "wg genkey zwrócił pusty klucz.",
    "backend.private_key_empty": "Klucz prywatny nie może być pusty.",
    "backend.public_key_generate_failed": "Nie udało się wyznaczyć klucza publicznego.",
    "backend.pubkey_failed": "Polecenie wg pubkey zakończyło się błędem.",
    "backend.pubkey_empty": "wg pubkey zwrócił pusty klucz.",
    "backend.config_empty": "Konfiguracja nie może być pusta.",
    "backend.config_nul": "Konfiguracja zawiera niedozwolony znak NUL.",
    "backend.invalid_backup_name": "Nieprawidłowa nazwa kopii zapasowej.",
    "client_store.client_exists": "Klient „{name}” jest już zapisany.",
    "provisioning.server_private_key_missing": "Konfiguracja serwera nie zawiera PrivateKey.",
    "serializer.unsupported_line_type": "Nieobsługiwany typ linii: {kind}",
    "error.with_detail": "{message}\\n\\nSzczegóły: {detail}",

    "sidebar.import_tunnel": "Importuj tunel",
    "import_tunnel.title": "Importuj tunel",
    "import_tunnel.filter": "Konfiguracja WireGuard (*.conf);;Wszystkie pliki (*)",
    "import_tunnel.name_invalid": (
        "Nazwa pliku „{name}” nie może być użyta jako nazwa tunelu. "
        "Użyj 1–15 znaków: liter, cyfr, podkreślenia, myślnika lub kropki."
    ),
    "import_tunnel.utf8_error": (
        "Wybrany plik nie jest poprawnym tekstem UTF-8."
    ),
    "import_tunnel.read_error": (
        "Nie udało się odczytać wybranego pliku.\n\n{error}"
    ),
    "import_tunnel.invalid_title": "Nieprawidłowa konfiguracja WireGuard",
    "import_tunnel.warning_title": "Ostrzeżenie konfiguracji",
    "import_tunnel.warning_body": (
        "{message}\n\nCzy mimo to zaimportować tę konfigurację?"
    ),
    "import_tunnel.success_title": "Tunel zaimportowany",
    "import_tunnel.success_body": (
        "Tunel „{name}” został pomyślnie zaimportowany."
    ),
})
