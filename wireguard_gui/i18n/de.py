STRINGS = {
    "language.name": "Deutsch",

    "app.subtitle": "Sichere Tunnelsteuerung",
    "app.checking": "Wird geprüft…",
    "global.no_active_tunnels": "○ Keine aktiven Tunnel",

    "sidebar.tunnels": "TUNNEL",
    "sidebar.add_tunnel": "+ Tunnel hinzufügen",
    "sidebar.refresh": "Aktualisieren",

    "tunnel.active": "● INTERFACE AKTIV",
    "tunnel.active_description": "Das WireGuard-Interface ist aktiv.",
    "tunnel.disconnected": "○ GETRENNT",
    "tunnel.disconnected_description": "Der Tunnel ist derzeit deaktiviert.",
    "tunnel.select": "Tunnel auswählen",
    "tunnel.select_help": "Wähle links einen Tunnel aus der Liste.",
    "tunnel.connect": "Verbinden",
    "tunnel.disconnect": "Trennen",
    "tunnel.card_active": "Aktiv",
    "tunnel.card_disconnected": "Getrennt",
    "tunnel.edit": "Konfiguration bearbeiten",
    "tunnel.delete": "Tunnel löschen",

    "metric.address_title": "Adresse",
    "metric.handshake_title": "Handshake",
    "metric.rx_title": "Empfangen",
    "metric.tx_title": "Gesendet",

    "metric.address": "Interface-Adresse",
    "metric.handshake": "Letzte Peer-Aktivität",
    "metric.rx": "Empfangene Daten",
    "metric.tx": "Gesendete Daten",

    "peer.heading": "PEERS",
    "peer.add_device": "+ Gerät hinzufügen",
    "peer.connect_hint": (
        "Verbinde den Tunnel, um Peer-Informationen anzuzeigen."
    ),
}

STRINGS.update({
    "add_tunnel.title": "Tunnel hinzufügen",
    "add_tunnel.prompt": "Name des neuen Tunnels:",
    "add_tunnel.ok": "OK",
    "add_tunnel.cancel": "Abbrechen",

    "wizard.window_title": "Neuer Tunnel — {name}",
    "wizard.title": "Neuen Tunnel konfigurieren",
    "wizard.description": (
        "Gib die grundlegenden Informationen ein. Binary Link Armor erstellt "
        "die WireGuard-Konfiguration für dich."
    ),

    "wizard.interface.title": "Dieses Gerät",
    "wizard.interface.help": (
        "Dies ist die Adresse, die dieses Gerät innerhalb des VPN verwendet. "
        "Du erhältst sie normalerweise vom VPN-Administrator oder aus der "
        "Serverkonfiguration."
    ),
    "wizard.address.title": "VPN-Adresse dieses Geräts",
    "wizard.address.placeholder": "z. B. 10.10.0.2/24",
    "wizard.address.help": (
        "Dies ist nicht die Adresse des VPN-Servers. Es ist die private "
        "Adresse, die diesem Gerät innerhalb des Tunnels zugewiesen wird."
    ),

    "wizard.dns_mode.title": "Welcher DNS soll verwendet werden?",
    "wizard.dns_mode.system": "System-DNS verwenden",
    "wizard.dns_mode.custom": "Eigenen DNS verwenden",
    "wizard.dns_mode.system_help": (
        "Die einfachste Option. Das System behält seine aktuellen DNS-Einstellungen."
    ),
    "wizard.dns_mode.custom_help": (
        "Der Tunnel verwendet den von dir angegebenen DNS-Server."
    ),
    "wizard.dns.title": "Eigener DNS-Server",
    "wizard.dns.placeholder": "z. B. 1.1.1.1",
    "wizard.dns.help": (
        "Gib die Adresse des DNS-Servers ein, der während der Tunnelverbindung "
        "verwendet werden soll."
    ),

    "wizard.peer.title": "Gegenstelle",
    "wizard.peer.help": (
        "Dies ist der WireGuard-Server oder ein anderes Gerät, mit dem du "
        "die Verbindung herstellen möchtest."
    ),
    "wizard.public_key.title": "Öffentlicher Schlüssel des Servers / Geräts",
    "wizard.public_key.placeholder": "44-stelligen WireGuard-Schlüssel einfügen",
    "wizard.public_key.help": (
        "Du benötigst den öffentlichen Schlüssel des Geräts, mit dem du dich "
        "verbinden möchtest. Du erhältst ihn normalerweise vom VPN-Administrator "
        "oder findest ihn in der Serverkonfiguration."
    ),
    "wizard.endpoint.title": "Serveradresse",
    "wizard.endpoint.placeholder": "z. B. vpn.example.com:51820",
    "wizard.endpoint.help": (
        "Gib den Hostnamen oder die IP-Adresse des Servers sowie den "
        "WireGuard-Port ein."
    ),

    "wizard.routing.title": "Was soll durch das VPN geleitet werden?",
    "wizard.routing.remote": "Nur das ausgewählte Netzwerk",
    "wizard.routing.full": "Gesamter Internetverkehr",
    "wizard.routing.custom": "Benutzerdefinierte Einstellungen",
    "wizard.routing.remote_help": (
        "Die häufigste Option. Der Internetzugang funktioniert normal, während "
        "nur der Verkehr zum ausgewählten Netzwerk durch das VPN geleitet wird."
    ),
    "wizard.routing.full_help": (
        "Der gesamte IPv4- und IPv6-Verkehr wird durch das VPN geleitet."
    ),
    "wizard.routing.custom_help": "Modus für fortgeschrittene Benutzer.",

    "wizard.allowed.title": "Entferntes Netzwerk",
    "wizard.allowed.placeholder": "z. B. 10.10.0.0/24",
    "wizard.allowed.custom_placeholder": "z. B. 10.10.0.0/24, 172.16.0.0/16",
    "wizard.allowed.help": (
        "Gib das Netzwerk ein, das auf der anderen Seite des Tunnels erreichbar ist."
    ),
    "wizard.allowed.custom_help": (
        "Gib ein oder mehrere Netzwerke durch Kommas getrennt ein."
    ),

    "wizard.keepalive.title": "Verbindung hinter Router/NAT aufrechterhalten",
    "wizard.keepalive.help": (
        "Empfohlen für Laptops, Heimnetzwerke und mobile Geräte. "
        "Binary Link Armor verwendet einen Wert von 25 Sekunden."
    ),

    "wizard.advanced": "Erweiterter Modus",
    "wizard.cancel": "Abbrechen",
    "wizard.create": "Tunnel erstellen",

    "wizard.validation.public_key": (
        "Der öffentliche Schlüssel muss ein gültiger 44-stelliger WireGuard-Schlüssel sein."
    ),
    "wizard.validation.endpoint": (
        "Gib eine Adresse mit Port ein, z. B. vpn.example.com:51820."
    ),
    "wizard.validation.allowed": (
        "Gib eine gültige Adresse oder ein Netzwerk ein, z. B. 10.10.0.0/24."
    ),
    "wizard.validation.keepalive": "Gib eine Zahl zwischen 0 und 65535 Sekunden ein.",
    "wizard.validation.public_key_ok": "Der öffentliche Schlüssel sieht gültig aus.",
    "wizard.validation.endpoint_ok": "Die Serveradresse sieht gültig aus.",
    "wizard.validation.address_missing": (
        "Gib die VPN-Adresse dieses Geräts ein, z. B. 10.10.0.2/24."
    ),
    "wizard.validation.endpoint_missing": (
        "Gib Serveradresse und Port ein, z. B. vpn.example.com:51820."
    ),
    "wizard.validation.network_missing": (
        "Gib ein über das VPN erreichbares Netzwerk ein, z. B. 10.10.0.0/24."
    ),
    "wizard.validation.dns_missing": "Gib eine DNS-Serveradresse ein, z. B. 1.1.1.1.",

    "wizard.status.errors": "Vervollständige oder korrigiere die markierten Felder.",
    "wizard.status.warnings": (
        "Die Konfiguration kann erstellt werden, aber prüfe die Warnungen."
    ),
    "wizard.status.ready": "Die Konfiguration ist bereit.",

    "wizard.advanced_title": "Neuer Tunnel — {name} — erweiterter Modus",
})

STRINGS.update({
    "device.window_title": "Gerät hinzufügen — {tunnel}",
    "device.title": "Gerät hinzufügen",
    "device.description": (
        "Erstelle einen neuen Peer für den Tunnel „{tunnel}“. Binary Link Armor "
        "generiert die Schlüssel und die QR-Konfiguration."
    ),
    "device.name.title": "Gerätename",
    "device.name.placeholder": "z. B. client-device",
    "device.name.help": (
        "Dieser Name wird von Binary Link Armor zur Identifizierung des Geräts verwendet."
    ),
    "device.address.title": "VPN-Adresse des Geräts",
    "device.address.placeholder": "z. B. 10.99.0.3/32",
    "device.address.help": (
        "Eine eindeutige Adresse für dieses Gerät innerhalb des WireGuard-Tunnels."
    ),
    "device.endpoint.title": "Server-Endpunkt",
    "device.endpoint.placeholder": "z. B. 192.168.0.150:51820",
    "device.endpoint.help": (
        "Die Adresse, unter der das Gerät diesen WireGuard-Tunnel erreichen kann."
    ),
    "device.routing.title": "Was soll durch das VPN geleitet werden?",
    "device.routing.remote": "Nur das Netzwerk dieses Tunnels",
    "device.routing.full": "Gesamter Internetverkehr",
    "device.routing.custom": "Benutzerdefinierte Einstellungen",
    "device.routing.default_help": (
        "Die sicherste Option für den Zugriff auf Geräte im VPN-Netzwerk."
    ),
    "device.routing.remote_help": (
        "Nur der Verkehr zum angegebenen Netzwerk wird durch das VPN geleitet."
    ),
    "device.routing.full_help": (
        "Der gesamte IPv4- und IPv6-Verkehr des Geräts wird durch das VPN geleitet."
    ),
    "device.routing.custom_help": (
        "Du kannst mehrere Netzwerke durch Kommas getrennt eingeben."
    ),
    "device.allowed.title": "Über das VPN erreichbare Netzwerke",
    "device.allowed.placeholder": "z. B. 10.99.0.0/24",
    "device.allowed.help": (
        "Gib ein oder mehrere Netzwerke durch Kommas getrennt ein."
    ),
    "device.dns.title": "DNS",
    "device.dns.system": "DNS nicht ändern",
    "device.dns.custom": "Eigener DNS",
    "device.dns_server.title": "DNS-Server",
    "device.dns_server.placeholder": "z. B. 1.1.1.1",
    "device.dns_server.help": (
        "Optionaler DNS-Server für Verbindungen über diesen Tunnel."
    ),
    "device.keepalive.title": "Verbindung hinter NAT aufrechterhalten",
    "device.keepalive.help": (
        "Empfohlen für iPhone, iPad, Laptops und mobile Geräte. Wert: 25 s."
    ),
    "device.cancel": "Abbrechen",
    "device.create": "Gerät erstellen",
    "device.validation.name_missing": "Gib einen Gerätenamen ein.",
    "device.validation.address_missing": "Gib die VPN-Adresse des Geräts ein.",
    "device.validation.address_invalid": "Die Geräteadresse ist ungültig.",
    "device.validation.endpoint_missing": "Gib den Server-Endpunkt ein.",
    "device.validation.endpoint_port": "Der Endpunkt muss einen Port enthalten.",
    "device.validation.network_missing": "Gib ein über das VPN erreichbares Netzwerk ein.",
    "device.validation.dns_missing": "Gib die Adresse des DNS-Servers ein.",
    "device.status.ready": "Die Gerätekonfiguration ist bereit.",

    "global.refreshing": "Aktualisieren…",
    "global.read_error": "Fehler beim Lesen von WireGuard",
    "global.active_tunnels.one": "{count} aktiver Tunnel",
    "global.active_tunnels.other": "{count} aktive Tunnel",

    "peer.active_empty": "Der Tunnel ist aktiv, hat aber keine Peers zurückgegeben.",
    "peer.count.one": "{count} Peer",
    "peer.count.other": "{count} Peers",
    "peer.no_tunnel_selected": "Kein Tunnel ausgewählt.",
})

STRINGS.update({
    "config_editor.window_title": "Konfiguration bearbeiten — {tunnel}",
    "config_editor.title": "Konfiguration: {tunnel}",
    "config_editor.description": (
        "Du bearbeitest die WireGuard-Konfigurationsdatei direkt. "
        "Private Schlüssel sind in diesem Fenster sichtbar."
    ),
    "config_editor.checking": "Konfiguration wird geprüft…",
    "config_editor.validate": "Prüfen",
    "config_editor.cancel": "Abbrechen",
    "config_editor.save": "Speichern",

    "config_editor.unsaved": "Nicht gespeicherte Änderungen",
    "config_editor.changed": (
        "Die Konfiguration wurde geändert — führe die Prüfung aus."
    ),
    "config_editor.more": " (+{count} weitere)",

    "config_editor.valid_warning": (
        "Die Konfiguration ist gültig. Warnung: {message}{suffix}"
    ),
    "config_editor.valid": "Die Konfiguration ist gültig.",

    "config_editor.invalid_title": "Ungültige Konfiguration",
    "config_editor.invalid_body": (
        "Die Konfiguration enthält Fehler. "
        "Behebe sie vor dem Speichern."
    ),

    "config_editor.discard_title": "Nicht gespeicherte Änderungen",
    "config_editor.discard_body": (
        "Die Konfiguration enthält nicht gespeicherte Änderungen.\n\n"
        "Möchtest du sie wirklich verwerfen?"
    ),
    "config_editor.discard": "Verwerfen",
    "config_editor.keep_editing": "Abbrechen",
})

STRINGS.update({
    "qr.window_title": "WireGuard-Konfiguration",
    "qr.heading": "Code in der WireGuard-App scannen",
    "qr.help": (
        "Öffne WireGuard auf deinem iPad oder iPhone, wähle "
        "„Add a Tunnel“ → „Create from QR Code“ und scanne den Code."
    ),
    "qr.warning": (
        "Dieser Code enthält den privaten Schlüssel der Konfiguration. "
        "Behandle ihn wie ein Passwort."
    ),
    "qr.done": "Fertig",
})

STRINGS.update({
    "peer_card.show_qr": "QR anzeigen",
    "peer_card.export": 'Konfiguration exportieren',
    "peer_card.edit_peer": 'Peer bearbeiten',
    "peer_card.copy_public_key": 'PublicKey kopieren',
    "peer_card.edit_peer_description": 'WireGuard-Parameter dieses Peers bearbeiten.',
    "peer_card.peer_not_found": "Peer was not found in the tunnel configuration.",
    "peer_card.revoke": 'Zugriff entziehen',
    "peer_card.revoke_confirm": 'Zugriff für „{name}“ wirklich entziehen?',
    "peer_card.rename": 'Umbenennen',
    "peer_card.rename_prompt": 'Neuer Gerätename:',
    "peer_card.endpoint": "ENDPUNKT",
    "peer_card.allowed_ips": "ERLAUBTE IPS",
    "peer_card.public_key": "ÖFFENTLICHER SCHLÜSSEL",
    "peer_card.handshake": "HANDSHAKE",

    "peer_card.no_handshake": "Kein Handshake",
    "peer_card.connected": "VERBUNDEN",
    "peer_card.inactive": "INAKTIV",
    "peer_card.revoked": 'ZUGRIFF ENTZOGEN',
    "peer_card.status_no_handshake": "KEIN HANDSHAKE",
    "peer_card.tunnel_disconnected": 'TUNNEL GETRENNT',

    "peer_card.seconds_ago": "vor {count} s",
    "peer_card.minutes_ago": "vor {count} Min.",
    "peer_card.hours_ago": "vor {count} Std.",
    "peer_card.days_ago": "vor {count} Tagen",

    "peer_card.rx": "RX",
    "peer_card.tx": "TX",
})

STRINGS.update({
    "editor.no_changes_title": "Keine Änderungen",
    "editor.no_changes_body": "Die Konfiguration wurde nicht geändert.",

    "editor.active_title": "Aktiver Tunnel",
    "editor.active_text": "Tunnel „{tunnel}“ ist aktiv.",
    "editor.active_info": (
        "Der Tunnel muss neu gestartet werden, damit die "
        "Konfigurationsänderungen wirksam werden."
    ),
    "editor.save_only": "Ohne Neustart speichern",
    "editor.save_restart": "Speichern und neu starten",
    "editor.cancel": "Abbrechen",

    "editor.restart_success_title": "Tunnel neu gestartet",
    "editor.restart_success_body": (
        "Die Konfiguration wurde gespeichert und der Tunnel neu gestartet."
    ),
    "editor.previous_backup": (
        "\n\nSicherung der vorherigen Konfiguration:\n{path}"
    ),

    "editor.restart_failed_title": "Tunnel-Neustart fehlgeschlagen",
    "editor.restart_failed_body": (
        "Die Konfiguration wurde gespeichert, aber der Tunnel "
        "konnte nicht neu gestartet werden."
    ),
    "editor.restore_previous": "Vorherige Konfiguration wiederherstellen",
    "editor.close": "Schließen",

    "editor.restore_failed_title": (
        "Konfiguration konnte nicht wiederhergestellt werden"
    ),

    "editor.restored_title": "Konfiguration wiederhergestellt",
    "editor.restored_body": (
        "Die vorherige Konfiguration wurde wiederhergestellt."
    ),
    "editor.recovery_backup": (
        "\n\nDie soeben zurückgesetzte Konfiguration wurde ebenfalls "
        "gesichert:\n{path}"
    ),
    "editor.retry_restart": (
        "\n\nSoll erneut versucht werden, den Tunnel neu zu starten?"
    ),

    "editor.still_down_title": "Tunnel weiterhin nicht verfügbar",
    "editor.still_down_body": (
        "Die vorherige Konfiguration wurde wiederhergestellt, aber der "
        "Tunnel konnte weiterhin nicht neu gestartet werden.\n\n{error}"
    ),
    "editor.restored_restarted_body": (
        "Die vorherige Konfiguration wurde wiederhergestellt und "
        "der Tunnel neu gestartet."
    ),

    "editor.saved_title": "Konfiguration gespeichert",
    "editor.saved_body": "Die Konfiguration wurde gespeichert.",
    "editor.backup_created": "\n\nSicherung erstellt:\n{path}",
    "editor.restart_pending": (
        "\n\nDer Tunnel verwendet weiterhin die vorherige Konfiguration. "
        "Die Änderungen werden nach einem Neustart wirksam."
    ),
})

STRINGS.update({
    "tunnel.disconnected_status": "○ GETRENNT",
    "metric.handshake_title": "Handshake",
    "metric.handshake_description": "Letzte Peer-Aktivität",
    "peer.section_title": "PEERS",
    "peer.connect_button": "Verbinden",
    "peer.zero": "0 Peers",

    "context.undo": "Rückgängig",
    "context.redo": "Wiederholen",
    "context.cut": "Ausschneiden",
    "context.copy": "Kopieren",
    "context.paste": "Einfügen",
    "context.delete": "Löschen",
    "context.select_all": "Alles auswählen",
})

STRINGS.update({
    "actions.name_empty": "Der Tunnelname darf nicht leer sein.",
    "actions.name_invalid": (
        "Ungültiger Tunnelname.\n\n"
        "Es sind nur Buchstaben, Zahlen und folgende Zeichen erlaubt: _ . -\n"
        "Maximale Länge: 15 Zeichen."
    ),
    "actions.name_exists": "Tunnel „{name}“ existiert bereits.",

    "actions.created_title": "Tunnel erstellt",
    "actions.created_body": "Tunnel „{name}“ wurde erstellt.",

    "actions.device_add_failed_title": "Gerät konnte nicht hinzugefügt werden",

    "actions.delete_title": "Tunnel löschen",
    "actions.delete_active_body": (
        "Ein aktiver Tunnel kann nicht gelöscht werden.\n\n"
        "Trennen Sie ihn zuerst."
    ),
    "actions.delete_confirm_body": (
        "Möchten Sie den Tunnel „{tunnel}“ wirklich löschen?\n\n"
        "Die Konfigurationsdatei wird aus /etc/wireguard entfernt."
    ),

    "actions.deleted_title": "Tunnel gelöscht",
    "actions.deleted_body": "Tunnel „{tunnel}“ wurde gelöscht.",
})

STRINGS.update({
    'validation.tunnel_name': 'Der Tunnelname darf nur Buchstaben, Zahlen, Punkte, Unterstriche und Bindestriche enthalten und muss 1 bis 15 Zeichen lang sein.',
    'validation.interface_private_key_missing': 'Der private Schlüssel der Schnittstelle fehlt.',
    'validation.interface_private_key_invalid': 'Der private Schlüssel ist kein gültiger 32-Byte-WireGuard-Base64-Schlüssel.',
    'validation.interface_address_missing': 'Für die Schnittstelle ist keine IP-Adresse konfiguriert.',
    'validation.interface_address_invalid': 'Ungültige Schnittstellenadresse: {address}',
    'validation.interface_dns_invalid': 'Ungültiger DNS-Server: {dns}',
    'validation.interface_listen_port': 'ListenPort muss eine Zahl zwischen 1 und 65535 sein.',
    'validation.interface_mtu': 'MTU muss eine Zahl zwischen 576 und 65535 sein.',
    'validation.peer_public_key_missing': 'Peer {peer}: Der öffentliche Schlüssel fehlt.',
    'validation.peer_public_key_invalid': 'Peer {peer}: Der öffentliche Schlüssel hat ein ungültiges Format.',
    'validation.peer_preshared_key_invalid': 'Peer {peer}: PresharedKey hat ein ungültiges Format.',
    'validation.peer_allowed_missing': 'Peer {peer}: AllowedIPs fehlt.',
    'validation.peer_allowed_invalid': 'Peer {peer}: Ungültige AllowedIPs: {value}',
    'validation.peer_endpoint_invalid': 'Peer {peer}: Der Endpoint muss das Format host:port oder [IPv6]:port haben.',
    'validation.peer_keepalive_invalid': 'Peer {peer}: PersistentKeepalive muss eine Zahl zwischen 0 und 65535 sein.',
    'parser.interface_duplicate': 'Die Konfiguration darf nur einen Abschnitt [Interface] enthalten.',
    'parser.interface_before_peer': 'Der Abschnitt [Interface] muss vor den Abschnitten [Peer] stehen.',
    'parser.peer_before_interface': 'Ein Abschnitt [Peer] darf nicht vor dem Abschnitt [Interface] stehen.',
    'parser.unknown_section': 'Unbekannter Abschnitt [{section}].',
    'parser.option_outside_section': 'Die Option befindet sich außerhalb eines Abschnitts.',
    'parser.interface_missing': 'Der erforderliche Abschnitt [Interface] fehlt.',
    'parser.section_header_invalid': 'Ungültige Abschnittsüberschrift.',
    'parser.section_name_empty': 'Der Abschnittsname ist leer.',
    'parser.option_expected': 'Eine Option im Format Schlüssel = Wert wurde erwartet.',
    'parser.option_name_empty': 'Der Optionsname ist leer.',
    'parser.line_error': 'Zeile {line}: {message}',
})

STRINGS.update({
    'backend.invalid_tunnel_name': 'Ungültiger Tunnelname.',
    'backend.timeout': 'Autorisierung oder Vorgang hat das Zeitlimit überschritten.',
    'backend.pkexec_missing': 'Das Programm pkexec wurde nicht gefunden.',
    'backend.authorization_cancelled': 'Die Autorisierung wurde abgebrochen.',
    'backend.authorization_failed': 'Die Autorisierung ist fehlgeschlagen.',
    'backend.helper_no_response': 'Der Helper hat keine Antwort zurückgegeben.',
    'backend.helper_invalid_json': 'Der Helper hat eine ungültige Antwort zurückgegeben.',
    'backend.helper_invalid_format': 'Der Helper hat eine Antwort in einem ungültigen Format zurückgegeben.',
    'backend.operation_failed': 'Der Vorgang ist fehlgeschlagen.',
    'backend.invalid_tunnel_list': 'Der Helper hat eine ungültige Tunnelliste zurückgegeben.',
    'backend.invalid_snapshot': 'Der Helper hat einen ungültigen Snapshot zurückgegeben.',
    'backend.config_missing': 'Der Helper hat keinen Konfigurationsinhalt zurückgegeben.',
    'backend.private_key_generate_failed': 'Der private WireGuard-Schlüssel konnte nicht erzeugt werden.',
    'backend.genkey_failed': 'Der Befehl wg genkey ist fehlgeschlagen.',
    'backend.genkey_empty': 'wg genkey hat einen leeren Schlüssel zurückgegeben.',
    'backend.private_key_empty': 'Der private Schlüssel darf nicht leer sein.',
    'backend.public_key_generate_failed': 'Der öffentliche Schlüssel konnte nicht abgeleitet werden.',
    'backend.pubkey_failed': 'Der Befehl wg pubkey ist fehlgeschlagen.',
    'backend.pubkey_empty': 'wg pubkey hat einen leeren Schlüssel zurückgegeben.',
    'backend.config_empty': 'Die Konfiguration darf nicht leer sein.',
    'backend.config_nul': 'Die Konfiguration enthält ein unzulässiges NUL-Zeichen.',
    'backend.invalid_backup_name': 'Ungültiger Name der Sicherungsdatei.',
    'client_store.client_exists': 'Client „{name}“ ist bereits gespeichert.',
    'provisioning.server_private_key_missing': 'Die Serverkonfiguration enthält keinen PrivateKey.',
    'serializer.unsupported_line_type': 'Nicht unterstützter Zeilentyp: {kind}',
    'error.with_detail': '{message}\n\nDetails: {detail}',
})
