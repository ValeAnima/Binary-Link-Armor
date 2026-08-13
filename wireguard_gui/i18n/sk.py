STRINGS = {
    "language.name": "Slovenčina",

    "app.subtitle": "Bezpečné ovládanie tunelov",
    "app.checking": "Kontrola…",
    "global.no_active_tunnels": "○ Žiadne aktívne tunely",

    "sidebar.tunnels": "TUNELY",
    "sidebar.add_tunnel": "+ Pridať tunel",
    "sidebar.refresh": "Obnoviť",

    "tunnel.active": "● ROZHRANIE AKTÍVNE",
    "tunnel.active_description": "Rozhranie WireGuard je aktívne.",
    "tunnel.disconnected": "○ ODPOJENÉ",
    "tunnel.disconnected_description": "Tunel je momentálne vypnutý.",
    "tunnel.select": "Vyberte tunel",
    "tunnel.select_help": "Vyberte tunel zo zoznamu vľavo.",
    "tunnel.connect": "Pripojiť",
    "tunnel.disconnect": "Odpojiť",
    "tunnel.card_active": "Aktívny",
    "tunnel.card_disconnected": "Odpojený",
    "tunnel.edit": "Upraviť konfiguráciu",
    "tunnel.delete": "Odstrániť tunel",

    "metric.address_title": "Adresa",
    "metric.handshake_title": "Handshake",
    "metric.rx_title": "Prijaté",
    "metric.tx_title": "Odoslané",

    "metric.address": "Adresa rozhrania",
    "metric.handshake": "Posledná aktivita peerov",
    "metric.rx": "Prijaté dáta",
    "metric.tx": "Odoslané dáta",

    "peer.heading": "PEERS",
    "peer.add_device": "+ Pridať zariadenie",
    "peer.connect_hint": (
        "Pripojte tunel pre zobrazenie informácií o peeroch."
    ),
}

STRINGS.update({
    "add_tunnel.title": "Pridať tunel",
    "add_tunnel.prompt": "Názov nového tunela:",
    "add_tunnel.ok": "OK",
    "add_tunnel.cancel": "Zrušiť",

    "wizard.window_title": "Nový tunel — {name}",
    "wizard.title": "Nastaviť nový tunel",
    "wizard.description": (
        "Zadajte základné informácie. Binary Link Armor pripraví "
        "konfiguráciu WireGuard za vás."
    ),

    "wizard.interface.title": "Toto zariadenie",
    "wizard.interface.help": (
        "Toto je adresa, ktorú bude zariadenie používať v sieti VPN. "
        "Zvyčajne ju získate od správcu VPN alebo z konfigurácie servera."
    ),
    "wizard.address.title": "VPN adresa tohto zariadenia",
    "wizard.address.placeholder": "napr. 10.10.0.2/24",
    "wizard.address.help": (
        "Nie je to adresa VPN servera. Je to súkromná adresa priradená "
        "tomuto zariadeniu v rámci tunela."
    ),

    "wizard.dns_mode.title": "Aký DNS použiť?",
    "wizard.dns_mode.system": "Použiť systémový DNS",
    "wizard.dns_mode.custom": "Použiť vlastný DNS",
    "wizard.dns_mode.system_help": (
        "Najjednoduchšia voľba. Systém si ponechá aktuálne nastavenia DNS."
    ),
    "wizard.dns_mode.custom_help": (
        "Tunel použije DNS server, ktorý zadáte."
    ),
    "wizard.dns.title": "Vlastný DNS server",
    "wizard.dns.placeholder": "napr. 1.1.1.1",
    "wizard.dns.help": (
        "Zadajte adresu DNS servera používaného počas aktívneho tunela."
    ),

    "wizard.peer.title": "Vzdialená strana",
    "wizard.peer.help": (
        "Ide o WireGuard server alebo iné zariadenie, s ktorým "
        "chcete nadviazať spojenie."
    ),
    "wizard.public_key.title": "Verejný kľúč servera / vzdialeného zariadenia",
    "wizard.public_key.placeholder": "vložte 44-znakový WireGuard kľúč",
    "wizard.public_key.help": (
        "Potrebujete verejný kľúč zariadenia, ku ktorému sa chcete pripojiť. "
        "Zvyčajne ho získate od správcu VPN alebo v konfigurácii servera."
    ),
    "wizard.endpoint.title": "Adresa servera",
    "wizard.endpoint.placeholder": "napr. vpn.example.com:51820",
    "wizard.endpoint.help": (
        "Zadajte názov hostiteľa alebo IP adresu servera a port WireGuard."
    ),

    "wizard.routing.title": "Čo má prechádzať cez VPN?",
    "wizard.routing.remote": "Len vybraná sieť",
    "wizard.routing.full": "Všetka internetová prevádzka",
    "wizard.routing.custom": "Vlastné nastavenia",
    "wizard.routing.remote_help": (
        "Najbežnejšia voľba. Internet funguje normálne a cez VPN prechádza "
        "iba prevádzka do vybranej siete."
    ),
    "wizard.routing.full_help": (
        "Všetka prevádzka IPv4 a IPv6 bude smerovaná cez VPN."
    ),
    "wizard.routing.custom_help": "Režim pre pokročilých používateľov.",

    "wizard.allowed.title": "Vzdialená sieť",
    "wizard.allowed.placeholder": "napr. 10.10.0.0/24",
    "wizard.allowed.custom_placeholder": "napr. 10.10.0.0/24, 172.16.0.0/16",
    "wizard.allowed.help": (
        "Zadajte sieť dostupnú na druhej strane tunela."
    ),
    "wizard.allowed.custom_help": (
        "Zadajte jednu alebo viac sietí oddelených čiarkami."
    ),

    "wizard.keepalive.title": "Udržiavať spojenie za routerom/NAT",
    "wizard.keepalive.help": (
        "Odporúčané pre notebooky, domáce siete a mobilné zariadenia. "
        "Binary Link Armor použije hodnotu 25 sekúnd."
    ),

    "wizard.advanced": "Pokročilý režim",
    "wizard.cancel": "Zrušiť",
    "wizard.create": "Vytvoriť tunel",

    "wizard.validation.public_key": (
        "Verejný kľúč musí byť platný 44-znakový WireGuard kľúč."
    ),
    "wizard.validation.endpoint": (
        "Zadajte adresu s portom, napr. vpn.example.com:51820."
    ),
    "wizard.validation.allowed": (
        "Zadajte platnú adresu alebo sieť, napr. 10.10.0.0/24."
    ),
    "wizard.validation.keepalive": "Zadajte počet sekúnd od 0 do 65535.",
    "wizard.validation.public_key_ok": "Verejný kľúč vyzerá platne.",
    "wizard.validation.endpoint_ok": "Adresa servera vyzerá platne.",
    "wizard.validation.address_missing": (
        "Zadajte VPN adresu tohto zariadenia, napr. 10.10.0.2/24."
    ),
    "wizard.validation.endpoint_missing": (
        "Zadajte adresu servera a port, napr. vpn.example.com:51820."
    ),
    "wizard.validation.network_missing": (
        "Zadajte sieť dostupnú cez VPN, napr. 10.10.0.0/24."
    ),
    "wizard.validation.dns_missing": (
        "Zadajte adresu DNS servera, napr. 1.1.1.1."
    ),

    "wizard.status.errors": "Doplňte alebo opravte zvýraznené polia.",
    "wizard.status.warnings": (
        "Konfiguráciu možno vytvoriť, ale skontrolujte upozornenia."
    ),
    "wizard.status.ready": "Konfigurácia je pripravená.",

    "wizard.advanced_title": "Nový tunel — {name} — pokročilý režim",
})

STRINGS.update({
    "device.window_title": "Pridať zariadenie — {tunnel}",
    "device.title": "Pridať zariadenie",
    "device.description": (
        "Vytvorte nového peera pre tunel „{tunnel}“. Binary Link Armor "
        "vygeneruje kľúče a QR konfiguráciu."
    ),
    "device.name.title": "Názov zariadenia",
    "device.name.placeholder": "napr. client-device",
    "device.name.help": (
        "Binary Link Armor použije tento názov na identifikáciu zariadenia."
    ),
    "device.address.title": "VPN adresa zariadenia",
    "device.address.placeholder": "napr. 10.99.0.3/32",
    "device.address.help": (
        "Jedinečná adresa tohto zariadenia v rámci tunela WireGuard."
    ),
    "device.endpoint.title": "Endpoint servera",
    "device.endpoint.placeholder": "napr. 192.168.0.150:51820",
    "device.endpoint.help": (
        "Adresa, na ktorej zariadenie nájde tento tunel WireGuard."
    ),
    "device.routing.title": "Čo má prechádzať cez VPN?",
    "device.routing.remote": "Len sieť tohto tunela",
    "device.routing.full": "Všetka internetová prevádzka",
    "device.routing.custom": "Vlastné nastavenia",
    "device.routing.default_help": (
        "Najbezpečnejšia voľba na prístup k zariadeniam vo VPN sieti."
    ),
    "device.routing.remote_help": (
        "Cez VPN bude prechádzať iba prevádzka do zadanej siete."
    ),
    "device.routing.full_help": (
        "Všetka IPv4 a IPv6 prevádzka zariadenia bude smerovaná cez VPN."
    ),
    "device.routing.custom_help": (
        "Môžete zadať viac sietí oddelených čiarkami."
    ),
    "device.allowed.title": "Siete dostupné cez VPN",
    "device.allowed.placeholder": "napr. 10.99.0.0/24",
    "device.allowed.help": (
        "Zadajte jednu alebo viac sietí oddelených čiarkami."
    ),
    "device.dns.title": "DNS",
    "device.dns.system": "Nemeniť DNS",
    "device.dns.custom": "Vlastný DNS",
    "device.dns_server.title": "DNS server",
    "device.dns_server.placeholder": "napr. 1.1.1.1",
    "device.dns_server.help": (
        "Voliteľný DNS používaný pri pripojení cez tento tunel."
    ),
    "device.keepalive.title": "Udržiavať spojenie za NAT",
    "device.keepalive.help": (
        "Odporúčané pre iPhone, iPad, notebooky a mobilné zariadenia. Hodnota: 25 s."
    ),
    "device.cancel": "Zrušiť",
    "device.create": "Vytvoriť zariadenie",
    "device.validation.name_missing": "Zadajte názov zariadenia.",
    "device.validation.address_missing": "Zadajte VPN adresu zariadenia.",
    "device.validation.address_invalid": "Adresa zariadenia je neplatná.",
    "device.validation.endpoint_missing": "Zadajte endpoint servera.",
    "device.validation.endpoint_port": "Endpoint musí obsahovať port.",
    "device.validation.network_missing": "Zadajte sieť dostupnú cez VPN.",
    "device.validation.dns_missing": "Zadajte adresu DNS servera.",
    "device.status.ready": "Konfigurácia zariadenia je pripravená.",

    "global.refreshing": "Obnovovanie…",
    "global.read_error": "Chyba pri čítaní WireGuard",
    "global.active_tunnels.one": "{count} aktívny tunel",
    "global.active_tunnels.other": "{count} aktívnych tunelov",

    "peer.active_empty": "Tunel je aktívny, ale nevrátil žiadnych peerov.",
    "peer.count.one": "{count} peer",
    "peer.count.other": "{count} peerov",
    "peer.no_tunnel_selected": "Nie je vybraný žiadny tunel.",
})

STRINGS.update({
    "config_editor.window_title": "Upraviť konfiguráciu — {tunnel}",
    "config_editor.title": "Konfigurácia: {tunnel}",
    "config_editor.description": (
        "Upravujete priamo konfiguračný súbor WireGuard. "
        "Súkromné kľúče sú v tomto okne viditeľné."
    ),
    "config_editor.checking": "Kontrola konfigurácie…",
    "config_editor.validate": "Skontrolovať",
    "config_editor.cancel": "Zrušiť",
    "config_editor.save": "Uložiť",

    "config_editor.unsaved": "Neuložené zmeny",
    "config_editor.changed": (
        "Konfigurácia bola zmenená — spustite kontrolu."
    ),
    "config_editor.more": " (+{count} ďalších)",

    "config_editor.valid_warning": (
        "Konfigurácia je platná. Upozornenie: {message}{suffix}"
    ),
    "config_editor.valid": "Konfigurácia je platná.",

    "config_editor.invalid_title": "Neplatná konfigurácia",
    "config_editor.invalid_body": (
        "Konfigurácia obsahuje chyby. "
        "Pred uložením ich opravte."
    ),

    "config_editor.discard_title": "Neuložené zmeny",
    "config_editor.discard_body": (
        "Konfigurácia obsahuje neuložené zmeny.\n\n"
        "Naozaj ich chcete zahodiť?"
    ),
    "config_editor.discard": "Zahodiť",
    "config_editor.keep_editing": "Zrušiť",
})

STRINGS.update({
    "qr.window_title": "Konfigurácia WireGuard",
    "qr.heading": "Naskenujte kód v aplikácii WireGuard",
    "qr.help": (
        "Na iPade alebo iPhone otvorte WireGuard, vyberte "
        "„Add a Tunnel“ → „Create from QR Code“ a naskenujte kód."
    ),
    "qr.warning": (
        "Tento kód obsahuje súkromný kľúč konfigurácie. "
        "Zaobchádzajte s ním ako s heslom."
    ),
    "qr.done": "Hotovo",
})

STRINGS.update({
    "peer_card.show_qr": "Zobraziť QR",
    "peer_card.export": 'Exportovať konfiguráciu',
    "peer_card.edit_peer": 'Edit peer',
    "peer_card.copy_public_key": 'Copy PublicKey',
    "peer_card.edit_peer_description": 'Edit the WireGuard parameters for this peer.',
    "peer_card.peer_not_found": "Peer was not found in the tunnel configuration.",
    "peer_card.revoke": 'Odvolať prístup',
    "peer_card.revoke_confirm": 'Odvolať prístup zariadeniu „{name}“?',
    "peer_card.rename": 'Premenovať',
    "peer_card.rename_prompt": 'Nový názov zariadenia:',
    "peer_card.endpoint": "KONCOVÝ BOD",
    "peer_card.allowed_ips": "POVOLENÉ IP",
    "peer_card.public_key": "VEREJNÝ KĽÚČ",
    "peer_card.handshake": "HANDSHAKE",

    "peer_card.no_handshake": "Žiadny handshake",
    "peer_card.connected": "PRIPOJENÉ",
    "peer_card.inactive": "NEAKTÍVNE",
    "peer_card.revoked": 'PRÍSTUP ODVOLANÝ',
    "peer_card.status_no_handshake": "ŽIADNY HANDSHAKE",
    "peer_card.tunnel_disconnected": 'TUNEL ODPOJENÝ',

    "peer_card.seconds_ago": "pred {count} s",
    "peer_card.minutes_ago": "pred {count} min",
    "peer_card.hours_ago": "pred {count} h",
    "peer_card.days_ago": "pred {count} d",

    "peer_card.rx": "RX",
    "peer_card.tx": "TX",
})

STRINGS.update({
    "editor.no_changes_title": "Žiadne zmeny",
    "editor.no_changes_body": "Konfigurácia nebola zmenená.",

    "editor.active_title": "Aktívny tunel",
    "editor.active_text": "Tunel „{tunnel}“ je aktívny.",
    "editor.active_info": (
        "Aby sa zmeny konfigurácie prejavili, je potrebné tunel reštartovať."
    ),
    "editor.save_only": "Uložiť bez reštartu",
    "editor.save_restart": "Uložiť a reštartovať",
    "editor.cancel": "Zrušiť",

    "editor.restart_success_title": "Tunel reštartovaný",
    "editor.restart_success_body": (
        "Konfigurácia bola uložená a tunel reštartovaný."
    ),
    "editor.previous_backup": (
        "\n\nZáloha predchádzajúcej konfigurácie:\n{path}"
    ),

    "editor.restart_failed_title": "Reštart tunela zlyhal",
    "editor.restart_failed_body": (
        "Konfigurácia bola uložená, ale tunel sa nepodarilo reštartovať."
    ),
    "editor.restore_previous": "Obnoviť predchádzajúcu konfiguráciu",
    "editor.close": "Zavrieť",

    "editor.restore_failed_title": "Konfiguráciu sa nepodarilo obnoviť",

    "editor.restored_title": "Konfigurácia obnovená",
    "editor.restored_body": "Predchádzajúca konfigurácia bola obnovená.",
    "editor.recovery_backup": (
        "\n\nKonfigurácia, ktorá bola práve vrátená späť, bola tiež "
        "zálohovaná:\n{path}"
    ),
    "editor.retry_restart": (
        "\n\nChcete sa znova pokúsiť reštartovať tunel?"
    ),

    "editor.still_down_title": "Tunel stále nie je dostupný",
    "editor.still_down_body": (
        "Predchádzajúca konfigurácia bola obnovená, ale reštart tunela "
        "sa stále nepodaril.\n\n{error}"
    ),
    "editor.restored_restarted_body": (
        "Predchádzajúca konfigurácia bola obnovená a tunel reštartovaný."
    ),

    "editor.saved_title": "Konfigurácia uložená",
    "editor.saved_body": "Konfigurácia bola uložená.",
    "editor.backup_created": "\n\nZáloha vytvorená:\n{path}",
    "editor.restart_pending": (
        "\n\nTunel stále používa predchádzajúcu konfiguráciu. "
        "Zmeny sa prejavia po jeho reštarte."
    ),
})

STRINGS.update({
    "tunnel.disconnected_status": "○ ODPOJENÉ",
    "metric.handshake_title": "Handshake",
    "metric.handshake_description": "Posledná aktivita peera",
    "peer.section_title": "PEERS",
    "peer.connect_button": "Pripojiť",
    "peer.zero": "0 peerov",

    "context.undo": "Späť",
    "context.redo": "Znova",
    "context.cut": "Vystrihnúť",
    "context.copy": "Kopírovať",
    "context.paste": "Prilepiť",
    "context.delete": "Odstrániť",
    "context.select_all": "Vybrať všetko",
})

STRINGS.update({
    "actions.name_empty": "Názov tunela nesmie byť prázdny.",
    "actions.name_invalid": (
        "Neplatný názov tunela.\n\n"
        "Povolené sú iba písmená, číslice a nasledujúce znaky: _ . -\n"
        "Maximálna dĺžka: 15 znakov."
    ),
    "actions.name_exists": "Tunel „{name}“ už existuje.",

    "actions.created_title": "Tunel vytvorený",
    "actions.created_body": "Tunel „{name}“ bol vytvorený.",

    "actions.device_add_failed_title": "Zariadenie sa nepodarilo pridať",

    "actions.delete_title": "Odstrániť tunel",
    "actions.delete_active_body": (
        "Aktívny tunel nie je možné odstrániť.\n\n"
        "Najprv ho odpojte."
    ),
    "actions.delete_confirm_body": (
        "Naozaj chcete odstrániť tunel „{tunnel}“?\n\n"
        "Konfiguračný súbor bude odstránený z /etc/wireguard."
    ),

    "actions.deleted_title": "Tunel odstránený",
    "actions.deleted_body": "Tunel „{tunnel}“ bol odstránený.",
})

STRINGS.update({
    'validation.tunnel_name': 'Názov tunela môže obsahovať iba písmená, číslice, bodky, podčiarkovníky a pomlčky a musí mať 1 až 15 znakov.',
    'validation.interface_private_key_missing': 'Chýba súkromný kľúč rozhrania.',
    'validation.interface_private_key_invalid': 'Súkromný kľúč nie je platný 32-bajtový kľúč WireGuard Base64.',
    'validation.interface_address_missing': 'Rozhranie nemá nakonfigurovanú IP adresu.',
    'validation.interface_address_invalid': 'Neplatná adresa rozhrania: {address}',
    'validation.interface_dns_invalid': 'Neplatný server DNS: {dns}',
    'validation.interface_listen_port': 'ListenPort musí byť číslo od 1 do 65535.',
    'validation.interface_mtu': 'MTU musí byť číslo od 576 do 65535.',
    'validation.peer_public_key_missing': 'Peer {peer}: chýba verejný kľúč.',
    'validation.peer_public_key_invalid': 'Peer {peer}: verejný kľúč má neplatný formát.',
    'validation.peer_preshared_key_invalid': 'Peer {peer}: PresharedKey má neplatný formát.',
    'validation.peer_allowed_missing': 'Peer {peer}: chýba AllowedIPs.',
    'validation.peer_allowed_invalid': 'Peer {peer}: neplatné AllowedIPs: {value}',
    'validation.peer_endpoint_invalid': 'Peer {peer}: endpoint musí mať formát host:port alebo [IPv6]:port.',
    'validation.peer_keepalive_invalid': 'Peer {peer}: PersistentKeepalive musí byť číslo od 0 do 65535.',
    'parser.interface_duplicate': 'Konfigurácia môže obsahovať iba jednu sekciu [Interface].',
    'parser.interface_before_peer': 'Sekcia [Interface] musí byť pred sekciami [Peer].',
    'parser.peer_before_interface': 'Sekcia [Peer] nesmie byť pred sekciou [Interface].',
    'parser.unknown_section': 'Neznáma sekcia [{section}].',
    'parser.option_outside_section': 'Voľba sa nachádza mimo sekcie.',
    'parser.interface_missing': 'Chýba požadovaná sekcia [Interface].',
    'parser.section_header_invalid': 'Neplatná hlavička sekcie.',
    'parser.section_name_empty': 'Názov sekcie je prázdny.',
    'parser.option_expected': 'Očakávala sa voľba vo formáte Kľúč = Hodnota.',
    'parser.option_name_empty': 'Názov voľby je prázdny.',
    'parser.line_error': 'Riadok {line}: {message}',
})

STRINGS.update({
    'backend.invalid_tunnel_name': 'Neplatný názov tunela.',
    'backend.timeout': 'Autorizácia alebo operácia prekročila časový limit.',
    'backend.pkexec_missing': 'Program pkexec sa nenašiel.',
    'backend.authorization_cancelled': 'Autorizácia bola zrušená.',
    'backend.authorization_failed': 'Autorizácia zlyhala.',
    'backend.helper_no_response': 'Pomocný program nevrátil odpoveď.',
    'backend.helper_invalid_json': 'Pomocný program vrátil neplatnú odpoveď.',
    'backend.helper_invalid_format': 'Pomocný program vrátil odpoveď v neplatnom formáte.',
    'backend.operation_failed': 'Operácia zlyhala.',
    'backend.invalid_tunnel_list': 'Pomocný program vrátil neplatný zoznam tunelov.',
    'backend.invalid_snapshot': 'Pomocný program vrátil neplatný snapshot.',
    'backend.config_missing': 'Pomocný program nevrátil obsah konfigurácie.',
    'backend.private_key_generate_failed': 'Nepodarilo sa vygenerovať súkromný kľúč WireGuard.',
    'backend.genkey_failed': 'Príkaz wg genkey zlyhal.',
    'backend.genkey_empty': 'wg genkey vrátil prázdny kľúč.',
    'backend.private_key_empty': 'Súkromný kľúč nesmie byť prázdny.',
    'backend.public_key_generate_failed': 'Nepodarilo sa odvodiť verejný kľúč.',
    'backend.pubkey_failed': 'Príkaz wg pubkey zlyhal.',
    'backend.pubkey_empty': 'wg pubkey vrátil prázdny kľúč.',
    'backend.config_empty': 'Konfigurácia nesmie byť prázdna.',
    'backend.config_nul': 'Konfigurácia obsahuje zakázaný znak NUL.',
    'backend.invalid_backup_name': 'Neplatný názov súboru zálohy.',
    'client_store.client_exists': 'Klient „{name}“ je už uložený.',
    'provisioning.server_private_key_missing': 'Konfigurácia servera neobsahuje PrivateKey.',
    'serializer.unsupported_line_type': 'Nepodporovaný typ riadku: {kind}',
    'error.with_detail': '{message}\n\nPodrobnosti: {detail}',
})
