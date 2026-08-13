STRINGS = {
    "language.name": "Čeština",

    "app.subtitle": "Bezpečné ovládání tunelů",
    "app.checking": "Kontrola…",
    "global.no_active_tunnels": "○ Žádné aktivní tunely",

    "sidebar.tunnels": "TUNELY",
    "sidebar.add_tunnel": "+ Přidat tunel",
    "sidebar.refresh": "Obnovit",

    "tunnel.active": "● ROZHRANÍ AKTIVNÍ",
    "tunnel.active_description": "Rozhraní WireGuard je aktivní.",
    "tunnel.disconnected": "○ ODPOJENO",
    "tunnel.disconnected_description": "Tunel je aktuálně vypnutý.",
    "tunnel.select": "Vyberte tunel",
    "tunnel.select_help": "Vyberte tunel ze seznamu vlevo.",
    "tunnel.connect": "Připojit",
    "tunnel.disconnect": "Odpojit",
    "tunnel.card_active": "Aktivní",
    "tunnel.card_disconnected": "Odpojeno",
    "tunnel.edit": "Upravit konfiguraci",
    "tunnel.delete": "Odstranit tunel",

    "metric.address_title": "Adresa",
    "metric.handshake_title": "Handshake",
    "metric.rx_title": "Přijato",
    "metric.tx_title": "Odesláno",

    "metric.address": "Adresa rozhraní",
    "metric.handshake": "Poslední aktivita peerů",
    "metric.rx": "Přijatá data",
    "metric.tx": "Odeslaná data",

    "peer.heading": "PEERS",
    "peer.add_device": "+ Přidat zařízení",
    "peer.connect_hint": (
        "Připojte tunel pro zobrazení informací o peerech."
    ),
}

STRINGS.update({
    "add_tunnel.title": "Přidat tunel",
    "add_tunnel.prompt": "Název nového tunelu:",
    "add_tunnel.ok": "OK",
    "add_tunnel.cancel": "Zrušit",

    "wizard.window_title": "Nový tunel — {name}",
    "wizard.title": "Nastavit nový tunel",
    "wizard.description": (
        "Zadejte základní informace. Binary Link Armor připraví "
        "konfiguraci WireGuard za vás."
    ),

    "wizard.interface.title": "Toto zařízení",
    "wizard.interface.help": (
        "Toto je adresa, kterou bude zařízení používat uvnitř VPN. "
        "Obvykle ji získáte od správce VPN nebo z konfigurace serveru."
    ),
    "wizard.address.title": "VPN adresa tohoto zařízení",
    "wizard.address.placeholder": "např. 10.10.0.2/24",
    "wizard.address.help": (
        "Nejde o adresu VPN serveru. Je to soukromá adresa přiřazená "
        "tomuto zařízení uvnitř tunelu."
    ),

    "wizard.dns_mode.title": "Jaký DNS použít?",
    "wizard.dns_mode.system": "Použít systémový DNS",
    "wizard.dns_mode.custom": "Použít vlastní DNS",
    "wizard.dns_mode.system_help": (
        "Nejjednodušší volba. Systém si ponechá současné nastavení DNS."
    ),
    "wizard.dns_mode.custom_help": (
        "Tunel použije DNS server, který zadáte."
    ),
    "wizard.dns.title": "Vlastní DNS server",
    "wizard.dns.placeholder": "např. 1.1.1.1",
    "wizard.dns.help": (
        "Zadejte adresu DNS serveru používaného během aktivního tunelu."
    ),

    "wizard.peer.title": "Vzdálená strana",
    "wizard.peer.help": (
        "Jedná se o WireGuard server nebo jiné zařízení, se kterým "
        "chcete navázat spojení."
    ),
    "wizard.public_key.title": "Veřejný klíč serveru / vzdáleného zařízení",
    "wizard.public_key.placeholder": "vložte 44znakový WireGuard klíč",
    "wizard.public_key.help": (
        "Potřebujete veřejný klíč zařízení, ke kterému se chcete připojit. "
        "Obvykle jej získáte od správce VPN nebo jej najdete v konfiguraci serveru."
    ),
    "wizard.endpoint.title": "Adresa serveru",
    "wizard.endpoint.placeholder": "např. vpn.example.com:51820",
    "wizard.endpoint.help": (
        "Zadejte název hostitele nebo IP adresu serveru a port WireGuard."
    ),

    "wizard.routing.title": "Co má procházet přes VPN?",
    "wizard.routing.remote": "Pouze vybraná síť",
    "wizard.routing.full": "Veškerý internetový provoz",
    "wizard.routing.custom": "Vlastní nastavení",
    "wizard.routing.remote_help": (
        "Nejběžnější volba. Internet funguje normálně a přes VPN prochází "
        "pouze provoz do vybrané sítě."
    ),
    "wizard.routing.full_help": (
        "Veškerý provoz IPv4 a IPv6 bude směrován přes VPN."
    ),
    "wizard.routing.custom_help": "Režim pro pokročilé uživatele.",

    "wizard.allowed.title": "Vzdálená síť",
    "wizard.allowed.placeholder": "např. 10.10.0.0/24",
    "wizard.allowed.custom_placeholder": "např. 10.10.0.0/24, 172.16.0.0/16",
    "wizard.allowed.help": (
        "Zadejte síť dostupnou na druhé straně tunelu."
    ),
    "wizard.allowed.custom_help": (
        "Zadejte jednu nebo více sítí oddělených čárkami."
    ),

    "wizard.keepalive.title": "Udržovat spojení za routerem/NAT",
    "wizard.keepalive.help": (
        "Doporučeno pro notebooky, domácí sítě a mobilní zařízení. "
        "Binary Link Armor použije hodnotu 25 sekund."
    ),

    "wizard.advanced": "Pokročilý režim",
    "wizard.cancel": "Zrušit",
    "wizard.create": "Vytvořit tunel",

    "wizard.validation.public_key": (
        "Veřejný klíč musí být platný 44znakový WireGuard klíč."
    ),
    "wizard.validation.endpoint": (
        "Zadejte adresu s portem, např. vpn.example.com:51820."
    ),
    "wizard.validation.allowed": (
        "Zadejte platnou adresu nebo síť, např. 10.10.0.0/24."
    ),
    "wizard.validation.keepalive": "Zadejte počet sekund od 0 do 65535.",
    "wizard.validation.public_key_ok": "Veřejný klíč vypadá platně.",
    "wizard.validation.endpoint_ok": "Adresa serveru vypadá platně.",
    "wizard.validation.address_missing": (
        "Zadejte VPN adresu tohoto zařízení, např. 10.10.0.2/24."
    ),
    "wizard.validation.endpoint_missing": (
        "Zadejte adresu serveru a port, např. vpn.example.com:51820."
    ),
    "wizard.validation.network_missing": (
        "Zadejte síť dostupnou přes VPN, např. 10.10.0.0/24."
    ),
    "wizard.validation.dns_missing": (
        "Zadejte adresu DNS serveru, např. 1.1.1.1."
    ),

    "wizard.status.errors": "Doplňte nebo opravte zvýrazněná pole.",
    "wizard.status.warnings": (
        "Konfiguraci lze vytvořit, ale zkontrolujte varování."
    ),
    "wizard.status.ready": "Konfigurace je připravena.",

    "wizard.advanced_title": "Nový tunel — {name} — pokročilý režim",
})

STRINGS.update({
    "device.window_title": "Přidat zařízení — {tunnel}",
    "device.title": "Přidat zařízení",
    "device.description": (
        "Vytvořte nový peer pro tunel „{tunnel}“. Binary Link Armor "
        "vygeneruje klíče a QR konfiguraci."
    ),
    "device.name.title": "Název zařízení",
    "device.name.placeholder": "např. client-device",
    "device.name.help": (
        "Binary Link Armor použije tento název k identifikaci zařízení."
    ),
    "device.address.title": "VPN adresa zařízení",
    "device.address.placeholder": "např. 10.99.0.3/32",
    "device.address.help": (
        "Jedinečná adresa tohoto zařízení uvnitř tunelu WireGuard."
    ),
    "device.endpoint.title": "Endpoint serveru",
    "device.endpoint.placeholder": "např. 192.168.0.150:51820",
    "device.endpoint.help": (
        "Adresa, na které zařízení najde tento tunel WireGuard."
    ),
    "device.routing.title": "Co má procházet přes VPN?",
    "device.routing.remote": "Pouze síť tohoto tunelu",
    "device.routing.full": "Veškerý internetový provoz",
    "device.routing.custom": "Vlastní nastavení",
    "device.routing.default_help": (
        "Nejbezpečnější volba pro přístup k zařízením ve VPN síti."
    ),
    "device.routing.remote_help": (
        "Přes VPN bude procházet pouze provoz do zadané sítě."
    ),
    "device.routing.full_help": (
        "Veškerý provoz IPv4 a IPv6 zařízení bude směrován přes VPN."
    ),
    "device.routing.custom_help": (
        "Můžete zadat několik sítí oddělených čárkami."
    ),
    "device.allowed.title": "Sítě dostupné přes VPN",
    "device.allowed.placeholder": "např. 10.99.0.0/24",
    "device.allowed.help": (
        "Zadejte jednu nebo více sítí oddělených čárkami."
    ),
    "device.dns.title": "DNS",
    "device.dns.system": "Neměnit DNS",
    "device.dns.custom": "Vlastní DNS",
    "device.dns_server.title": "DNS server",
    "device.dns_server.placeholder": "např. 1.1.1.1",
    "device.dns_server.help": (
        "Volitelný DNS používaný při připojení přes tento tunel."
    ),
    "device.keepalive.title": "Udržovat spojení za NAT",
    "device.keepalive.help": (
        "Doporučeno pro iPhone, iPad, notebooky a mobilní zařízení. Hodnota: 25 s."
    ),
    "device.cancel": "Zrušit",
    "device.create": "Vytvořit zařízení",
    "device.validation.name_missing": "Zadejte název zařízení.",
    "device.validation.address_missing": "Zadejte VPN adresu zařízení.",
    "device.validation.address_invalid": "Adresa zařízení je neplatná.",
    "device.validation.endpoint_missing": "Zadejte endpoint serveru.",
    "device.validation.endpoint_port": "Endpoint musí obsahovat port.",
    "device.validation.network_missing": "Zadejte síť dostupnou přes VPN.",
    "device.validation.dns_missing": "Zadejte adresu DNS serveru.",
    "device.status.ready": "Konfigurace zařízení je připravena.",

    "global.refreshing": "Obnovování…",
    "global.read_error": "Chyba při čtení WireGuard",
    "global.active_tunnels.one": "{count} aktivní tunel",
    "global.active_tunnels.other": "{count} aktivních tunelů",

    "peer.active_empty": "Tunel je aktivní, ale nevrátil žádné peery.",
    "peer.count.one": "{count} peer",
    "peer.count.other": "{count} peerů",
    "peer.no_tunnel_selected": "Není vybrán žádný tunel.",
})

STRINGS.update({
    "config_editor.window_title": "Upravit konfiguraci — {tunnel}",
    "config_editor.title": "Konfigurace: {tunnel}",
    "config_editor.description": (
        "Upravujete přímo konfigurační soubor WireGuard. "
        "Soukromé klíče jsou v tomto okně viditelné."
    ),
    "config_editor.checking": "Kontrola konfigurace…",
    "config_editor.validate": "Zkontrolovat",
    "config_editor.cancel": "Zrušit",
    "config_editor.save": "Uložit",

    "config_editor.unsaved": "Neuložené změny",
    "config_editor.changed": (
        "Konfigurace byla změněna — spusťte kontrolu."
    ),
    "config_editor.more": " (+{count} dalších)",

    "config_editor.valid_warning": (
        "Konfigurace je platná. Upozornění: {message}{suffix}"
    ),
    "config_editor.valid": "Konfigurace je platná.",

    "config_editor.invalid_title": "Neplatná konfigurace",
    "config_editor.invalid_body": (
        "Konfigurace obsahuje chyby. "
        "Před uložením je opravte."
    ),

    "config_editor.discard_title": "Neuložené změny",
    "config_editor.discard_body": (
        "Konfigurace obsahuje neuložené změny.\n\n"
        "Opravdu je chcete zahodit?"
    ),
    "config_editor.discard": "Zahodit",
    "config_editor.keep_editing": "Zrušit",
})

STRINGS.update({
    "qr.window_title": "Konfigurace WireGuard",
    "qr.heading": "Naskenujte kód v aplikaci WireGuard",
    "qr.help": (
        "Na iPadu nebo iPhonu otevřete WireGuard, zvolte "
        "„Add a Tunnel“ → „Create from QR Code“ a naskenujte kód."
    ),
    "qr.warning": (
        "Tento kód obsahuje soukromý klíč konfigurace. "
        "Zacházejte s ním jako s heslem."
    ),
    "qr.done": "Hotovo",
})

STRINGS.update({
    "peer_card.show_qr": "Zobrazit QR",
    "peer_card.export": 'Exportovat konfiguraci',
    "peer_card.edit_peer": 'Edit peer',
    "peer_card.copy_public_key": 'Copy PublicKey',
    "peer_card.edit_peer_description": 'Edit the WireGuard parameters for this peer.',
    "peer_card.peer_not_found": "Peer was not found in the tunnel configuration.",
    "peer_card.revoke": 'Odebrat přístup',
    "peer_card.revoke_confirm": 'Odebrat zařízení „{name}“ přístup?',
    "peer_card.rename": 'Přejmenovat',
    "peer_card.rename_prompt": 'Nový název zařízení:',
    "peer_card.endpoint": "KONCOVÝ BOD",
    "peer_card.allowed_ips": "POVOLENÉ IP",
    "peer_card.public_key": "VEŘEJNÝ KLÍČ",
    "peer_card.handshake": "HANDSHAKE",

    "peer_card.no_handshake": "Žádný handshake",
    "peer_card.connected": "PŘIPOJENO",
    "peer_card.inactive": "NEAKTIVNÍ",
    "peer_card.revoked": 'PŘÍSTUP ODEBRÁN',
    "peer_card.status_no_handshake": "ŽÁDNÝ HANDSHAKE",
    "peer_card.tunnel_disconnected": 'TUNEL ODPOJEN',

    "peer_card.seconds_ago": "před {count} s",
    "peer_card.minutes_ago": "před {count} min",
    "peer_card.hours_ago": "před {count} h",
    "peer_card.days_ago": "před {count} d",

    "peer_card.rx": "RX",
    "peer_card.tx": "TX",
})

STRINGS.update({
    "editor.no_changes_title": "Žádné změny",
    "editor.no_changes_body": "Konfigurace nebyla změněna.",

    "editor.active_title": "Aktivní tunel",
    "editor.active_text": "Tunel „{tunnel}“ je aktivní.",
    "editor.active_info": (
        "Aby se změny konfigurace projevily, je nutné tunel restartovat."
    ),
    "editor.save_only": "Uložit bez restartu",
    "editor.save_restart": "Uložit a restartovat",
    "editor.cancel": "Zrušit",

    "editor.restart_success_title": "Tunel restartován",
    "editor.restart_success_body": (
        "Konfigurace byla uložena a tunel restartován."
    ),
    "editor.previous_backup": (
        "\n\nZáloha předchozí konfigurace:\n{path}"
    ),

    "editor.restart_failed_title": "Restart tunelu se nezdařil",
    "editor.restart_failed_body": (
        "Konfigurace byla uložena, ale tunel se nepodařilo restartovat."
    ),
    "editor.restore_previous": "Obnovit předchozí konfiguraci",
    "editor.close": "Zavřít",

    "editor.restore_failed_title": "Konfiguraci se nepodařilo obnovit",

    "editor.restored_title": "Konfigurace obnovena",
    "editor.restored_body": "Předchozí konfigurace byla obnovena.",
    "editor.recovery_backup": (
        "\n\nKonfigurace, která byla právě vrácena zpět, byla také "
        "zálohována:\n{path}"
    ),
    "editor.retry_restart": (
        "\n\nChcete se znovu pokusit restartovat tunel?"
    ),

    "editor.still_down_title": "Tunel stále není dostupný",
    "editor.still_down_body": (
        "Předchozí konfigurace byla obnovena, ale restart tunelu "
        "se stále nezdařil.\n\n{error}"
    ),
    "editor.restored_restarted_body": (
        "Předchozí konfigurace byla obnovena a tunel restartován."
    ),

    "editor.saved_title": "Konfigurace uložena",
    "editor.saved_body": "Konfigurace byla uložena.",
    "editor.backup_created": "\n\nZáloha vytvořena:\n{path}",
    "editor.restart_pending": (
        "\n\nTunel stále používá předchozí konfiguraci. "
        "Změny se projeví po jeho restartu."
    ),
})

STRINGS.update({
    "tunnel.disconnected_status": "○ ODPOJENO",
    "metric.handshake_title": "Handshake",
    "metric.handshake_description": "Poslední aktivita peeru",
    "peer.section_title": "PEERS",
    "peer.connect_button": "Připojit",
    "peer.zero": "0 peerů",

    "context.undo": "Zpět",
    "context.redo": "Znovu",
    "context.cut": "Vyjmout",
    "context.copy": "Kopírovat",
    "context.paste": "Vložit",
    "context.delete": "Odstranit",
    "context.select_all": "Vybrat vše",
})

STRINGS.update({
    "actions.name_empty": "Název tunelu nesmí být prázdný.",
    "actions.name_invalid": (
        "Neplatný název tunelu.\n\n"
        "Jsou povolena pouze písmena, číslice a následující znaky: _ . -\n"
        "Maximální délka: 15 znaků."
    ),
    "actions.name_exists": "Tunel „{name}“ již existuje.",

    "actions.created_title": "Tunel vytvořen",
    "actions.created_body": "Tunel „{name}“ byl vytvořen.",

    "actions.device_add_failed_title": "Zařízení se nepodařilo přidat",

    "actions.delete_title": "Odstranit tunel",
    "actions.delete_active_body": (
        "Aktivní tunel nelze odstranit.\n\n"
        "Nejprve jej odpojte."
    ),
    "actions.delete_confirm_body": (
        "Opravdu chcete odstranit tunel „{tunnel}“?\n\n"
        "Konfigurační soubor bude odstraněn z /etc/wireguard."
    ),

    "actions.deleted_title": "Tunel odstraněn",
    "actions.deleted_body": "Tunel „{tunnel}“ byl odstraněn.",
})

STRINGS.update({
    'validation.tunnel_name': 'Název tunelu smí obsahovat pouze písmena, číslice, tečky, podtržítka a pomlčky a musí mít 1 až 15 znaků.',
    'validation.interface_private_key_missing': 'Chybí soukromý klíč rozhraní.',
    'validation.interface_private_key_invalid': 'Soukromý klíč není platný 32bajtový klíč WireGuard Base64.',
    'validation.interface_address_missing': 'Rozhraní nemá nakonfigurovanou IP adresu.',
    'validation.interface_address_invalid': 'Neplatná adresa rozhraní: {address}',
    'validation.interface_dns_invalid': 'Neplatný server DNS: {dns}',
    'validation.interface_listen_port': 'ListenPort musí být číslo od 1 do 65535.',
    'validation.interface_mtu': 'MTU musí být číslo od 576 do 65535.',
    'validation.peer_public_key_missing': 'Peer {peer}: chybí veřejný klíč.',
    'validation.peer_public_key_invalid': 'Peer {peer}: veřejný klíč má neplatný formát.',
    'validation.peer_preshared_key_invalid': 'Peer {peer}: PresharedKey má neplatný formát.',
    'validation.peer_allowed_missing': 'Peer {peer}: chybí AllowedIPs.',
    'validation.peer_allowed_invalid': 'Peer {peer}: neplatné AllowedIPs: {value}',
    'validation.peer_endpoint_invalid': 'Peer {peer}: endpoint musí mít formát host:port nebo [IPv6]:port.',
    'validation.peer_keepalive_invalid': 'Peer {peer}: PersistentKeepalive musí být číslo od 0 do 65535.',
    'parser.interface_duplicate': 'Konfigurace může obsahovat pouze jednu sekci [Interface].',
    'parser.interface_before_peer': 'Sekce [Interface] musí být před sekcemi [Peer].',
    'parser.peer_before_interface': 'Sekce [Peer] nesmí být před sekcí [Interface].',
    'parser.unknown_section': 'Neznámá sekce [{section}].',
    'parser.option_outside_section': 'Volba se nachází mimo sekci.',
    'parser.interface_missing': 'Chybí požadovaná sekce [Interface].',
    'parser.section_header_invalid': 'Neplatná hlavička sekce.',
    'parser.section_name_empty': 'Název sekce je prázdný.',
    'parser.option_expected': 'Očekávána byla volba ve formátu Klíč = Hodnota.',
    'parser.option_name_empty': 'Název volby je prázdný.',
    'parser.line_error': 'Řádek {line}: {message}',
})

STRINGS.update({
    'backend.invalid_tunnel_name': 'Neplatný název tunelu.',
    'backend.timeout': 'Autorizace nebo operace překročila časový limit.',
    'backend.pkexec_missing': 'Program pkexec nebyl nalezen.',
    'backend.authorization_cancelled': 'Autorizace byla zrušena.',
    'backend.authorization_failed': 'Autorizace selhala.',
    'backend.helper_no_response': 'Pomocný program nevrátil odpověď.',
    'backend.helper_invalid_json': 'Pomocný program vrátil neplatnou odpověď.',
    'backend.helper_invalid_format': 'Pomocný program vrátil odpověď v neplatném formátu.',
    'backend.operation_failed': 'Operace selhala.',
    'backend.invalid_tunnel_list': 'Pomocný program vrátil neplatný seznam tunelů.',
    'backend.invalid_snapshot': 'Pomocný program vrátil neplatný snapshot.',
    'backend.config_missing': 'Pomocný program nevrátil obsah konfigurace.',
    'backend.private_key_generate_failed': 'Nepodařilo se vygenerovat soukromý klíč WireGuard.',
    'backend.genkey_failed': 'Příkaz wg genkey selhal.',
    'backend.genkey_empty': 'wg genkey vrátil prázdný klíč.',
    'backend.private_key_empty': 'Soukromý klíč nesmí být prázdný.',
    'backend.public_key_generate_failed': 'Nepodařilo se odvodit veřejný klíč.',
    'backend.pubkey_failed': 'Příkaz wg pubkey selhal.',
    'backend.pubkey_empty': 'wg pubkey vrátil prázdný klíč.',
    'backend.config_empty': 'Konfigurace nesmí být prázdná.',
    'backend.config_nul': 'Konfigurace obsahuje zakázaný znak NUL.',
    'backend.invalid_backup_name': 'Neplatný název souboru zálohy.',
    'client_store.client_exists': 'Klient „{name}“ je již uložen.',
    'provisioning.server_private_key_missing': 'Konfigurace serveru neobsahuje PrivateKey.',
    'serializer.unsupported_line_type': 'Nepodporovaný typ řádku: {kind}',
    'error.with_detail': '{message}\n\nPodrobnosti: {detail}',
})
