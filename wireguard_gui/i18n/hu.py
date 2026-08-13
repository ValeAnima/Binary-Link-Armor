STRINGS = {
    "language.name": "Magyar",

    "app.subtitle": "Biztonságos alagútvezérlés",
    "app.checking": "Ellenőrzés…",
    "global.no_active_tunnels": "○ Nincs aktív alagút",

    "sidebar.tunnels": "ALAGUTAK",
    "sidebar.add_tunnel": "+ Alagút hozzáadása",
    "sidebar.refresh": "Frissítés",

    "tunnel.active": "● INTERFÉSZ AKTÍV",
    "tunnel.active_description": "A WireGuard interfész aktív.",
    "tunnel.disconnected": "○ LEVÁLASZTVA",
    "tunnel.disconnected_description": "Az alagút jelenleg ki van kapcsolva.",
    "tunnel.select": "Alagút kiválasztása",
    "tunnel.select_help": "Válasszon egy alagutat a bal oldali listából.",
    "tunnel.connect": "Csatlakozás",
    "tunnel.disconnect": "Leválasztás",
    "tunnel.card_active": "Aktív",
    "tunnel.card_disconnected": "Leválasztva",
    "tunnel.edit": "Konfiguráció szerkesztése",
    "tunnel.delete": "Alagút törlése",

    "metric.address_title": "Cím",
    "metric.handshake_title": "Handshake",
    "metric.rx_title": "Fogadott",
    "metric.tx_title": "Küldött",

    "metric.address": "Interfész címe",
    "metric.handshake": "Legutóbbi peer aktivitás",
    "metric.rx": "Fogadott adatok",
    "metric.tx": "Küldött adatok",

    "peer.heading": "PEERS",
    "peer.add_device": "+ Eszköz hozzáadása",
    "peer.connect_hint": (
        "Csatlakoztassa az alagutat a peer információk megtekintéséhez."
    ),
}

STRINGS.update({
    "add_tunnel.title": "Alagút hozzáadása",
    "add_tunnel.prompt": "Az új alagút neve:",
    "add_tunnel.ok": "OK",
    "add_tunnel.cancel": "Mégse",

    "wizard.window_title": "Új alagút — {name}",
    "wizard.title": "Új alagút beállítása",
    "wizard.description": (
        "Adja meg az alapvető adatokat. A Binary Link Armor elkészíti "
        "a WireGuard konfigurációt."
    ),

    "wizard.interface.title": "Ez az eszköz",
    "wizard.interface.help": (
        "Ez az a cím, amelyet az eszköz a VPN-en belül használ. "
        "Általában a VPN rendszergazdájától kapja meg, vagy a szerver "
        "konfigurációjában található."
    ),
    "wizard.address.title": "Az eszköz VPN-címe",
    "wizard.address.placeholder": "pl. 10.10.0.2/24",
    "wizard.address.help": (
        "Ez nem a VPN-szerver címe. Ez az eszközhöz az alagúton belül "
        "hozzárendelt privát cím."
    ),

    "wizard.dns_mode.title": "Melyik DNS legyen használva?",
    "wizard.dns_mode.system": "Rendszer DNS használata",
    "wizard.dns_mode.custom": "Egyéni DNS használata",
    "wizard.dns_mode.system_help": (
        "A legegyszerűbb választás. A rendszer megtartja a jelenlegi DNS-beállításokat."
    ),
    "wizard.dns_mode.custom_help": (
        "Az alagút az Ön által megadott DNS-kiszolgálót használja."
    ),
    "wizard.dns.title": "Egyéni DNS-kiszolgáló",
    "wizard.dns.placeholder": "pl. 1.1.1.1",
    "wizard.dns.help": (
        "Adja meg az alagút működése közben használandó DNS-kiszolgáló címét."
    ),

    "wizard.peer.title": "Távoli oldal",
    "wizard.peer.help": (
        "Ez a WireGuard-szerver vagy másik eszköz, amellyel kapcsolatot szeretne létrehozni."
    ),
    "wizard.public_key.title": "A szerver / távoli eszköz nyilvános kulcsa",
    "wizard.public_key.placeholder": "illessze be a 44 karakteres WireGuard kulcsot",
    "wizard.public_key.help": (
        "Szüksége van annak az eszköznek a nyilvános kulcsára, amelyhez csatlakozni szeretne. "
        "Általában a VPN rendszergazdájától kapja meg, vagy a szerver konfigurációjában található."
    ),
    "wizard.endpoint.title": "Szerver címe",
    "wizard.endpoint.placeholder": "pl. vpn.example.com:51820",
    "wizard.endpoint.help": (
        "Adja meg a szerver hosztnevét vagy IP-címét és a WireGuard portot."
    ),

    "wizard.routing.title": "Mi haladjon át a VPN-en?",
    "wizard.routing.remote": "Csak a kiválasztott hálózat",
    "wizard.routing.full": "Minden internetforgalom",
    "wizard.routing.custom": "Egyéni beállítások",
    "wizard.routing.remote_help": (
        "A leggyakoribb választás. Az internet normálisan működik, és csak "
        "a kiválasztott hálózat felé irányuló forgalom halad át a VPN-en."
    ),
    "wizard.routing.full_help": (
        "Minden IPv4- és IPv6-forgalom a VPN-en keresztül halad."
    ),
    "wizard.routing.custom_help": "Haladó felhasználóknak szánt mód.",

    "wizard.allowed.title": "Távoli hálózat",
    "wizard.allowed.placeholder": "pl. 10.10.0.0/24",
    "wizard.allowed.custom_placeholder": "pl. 10.10.0.0/24, 172.16.0.0/16",
    "wizard.allowed.help": (
        "Adja meg az alagút másik oldalán elérhető hálózatot."
    ),
    "wizard.allowed.custom_help": (
        "Adjon meg egy vagy több, vesszővel elválasztott hálózatot."
    ),

    "wizard.keepalive.title": "Kapcsolat fenntartása router/NAT mögött",
    "wizard.keepalive.help": (
        "Ajánlott laptopokhoz, otthoni hálózatokhoz és mobileszközökhöz. "
        "A Binary Link Armor 25 másodperces értéket használ."
    ),

    "wizard.advanced": "Haladó mód",
    "wizard.cancel": "Mégse",
    "wizard.create": "Alagút létrehozása",

    "wizard.validation.public_key": (
        "A nyilvános kulcsnak érvényes, 44 karakteres WireGuard kulcsnak kell lennie."
    ),
    "wizard.validation.endpoint": (
        "Adjon meg címet porttal, pl. vpn.example.com:51820."
    ),
    "wizard.validation.allowed": (
        "Adjon meg érvényes címet vagy hálózatot, pl. 10.10.0.0/24."
    ),
    "wizard.validation.keepalive": "Adjon meg 0 és 65535 közötti másodpercértéket.",
    "wizard.validation.public_key_ok": "A nyilvános kulcs érvényesnek tűnik.",
    "wizard.validation.endpoint_ok": "A szerver címe érvényesnek tűnik.",
    "wizard.validation.address_missing": (
        "Adja meg az eszköz VPN-címét, pl. 10.10.0.2/24."
    ),
    "wizard.validation.endpoint_missing": (
        "Adja meg a szerver címét és portját, pl. vpn.example.com:51820."
    ),
    "wizard.validation.network_missing": (
        "Adjon meg VPN-en keresztül elérhető hálózatot, pl. 10.10.0.0/24."
    ),
    "wizard.validation.dns_missing": (
        "Adja meg egy DNS-kiszolgáló címét, pl. 1.1.1.1."
    ),

    "wizard.status.errors": "Töltse ki vagy javítsa a kiemelt mezőket.",
    "wizard.status.warnings": (
        "A konfiguráció létrehozható, de ellenőrizze a figyelmeztetéseket."
    ),
    "wizard.status.ready": "A konfiguráció elkészült.",

    "wizard.advanced_title": "Új alagút — {name} — haladó mód",
})

STRINGS.update({
    "device.window_title": "Eszköz hozzáadása — {tunnel}",
    "device.title": "Eszköz hozzáadása",
    "device.description": (
        "Hozzon létre új peert a(z) „{tunnel}” alagúthoz. A Binary Link Armor "
        "létrehozza a kulcsokat és a QR-konfigurációt."
    ),
    "device.name.title": "Eszköz neve",
    "device.name.placeholder": "pl. client-device",
    "device.name.help": (
        "A Binary Link Armor ezt a nevet használja az eszköz azonosításához."
    ),
    "device.address.title": "Az eszköz VPN-címe",
    "device.address.placeholder": "pl. 10.99.0.3/32",
    "device.address.help": (
        "Egyedi cím ehhez az eszközhöz a WireGuard alagúton belül."
    ),
    "device.endpoint.title": "Szerver endpoint",
    "device.endpoint.placeholder": "pl. 192.168.0.150:51820",
    "device.endpoint.help": (
        "Az a cím, amelyen az eszköz eléri ezt a WireGuard alagutat."
    ),
    "device.routing.title": "Mi haladjon át a VPN-en?",
    "device.routing.remote": "Csak ennek az alagútnak a hálózata",
    "device.routing.full": "Minden internetforgalom",
    "device.routing.custom": "Egyéni beállítások",
    "device.routing.default_help": (
        "A legbiztonságosabb választás a VPN-hálózat eszközeinek eléréséhez."
    ),
    "device.routing.remote_help": (
        "Csak a megadott hálózat felé irányuló forgalom halad át a VPN-en."
    ),
    "device.routing.full_help": (
        "Az eszköz teljes IPv4- és IPv6-forgalma a VPN-en keresztül halad."
    ),
    "device.routing.custom_help": (
        "Több hálózatot is megadhat vesszővel elválasztva."
    ),
    "device.allowed.title": "VPN-en keresztül elérhető hálózatok",
    "device.allowed.placeholder": "pl. 10.99.0.0/24",
    "device.allowed.help": (
        "Adjon meg egy vagy több hálózatot vesszővel elválasztva."
    ),
    "device.dns.title": "DNS",
    "device.dns.system": "DNS változatlanul hagyása",
    "device.dns.custom": "Egyéni DNS",
    "device.dns_server.title": "DNS-kiszolgáló",
    "device.dns_server.placeholder": "pl. 1.1.1.1",
    "device.dns_server.help": (
        "Opcionális DNS, amelyet az alagúton keresztüli kapcsolat használ."
    ),
    "device.keepalive.title": "Kapcsolat fenntartása NAT mögött",
    "device.keepalive.help": (
        "Ajánlott iPhone, iPad, laptopok és mobileszközök számára. Érték: 25 s."
    ),
    "device.cancel": "Mégse",
    "device.create": "Eszköz létrehozása",
    "device.validation.name_missing": "Adja meg az eszköz nevét.",
    "device.validation.address_missing": "Adja meg az eszköz VPN-címét.",
    "device.validation.address_invalid": "Az eszköz címe érvénytelen.",
    "device.validation.endpoint_missing": "Adja meg a szerver endpointját.",
    "device.validation.endpoint_port": "Az endpointnak portot is kell tartalmaznia.",
    "device.validation.network_missing": "Adjon meg VPN-en keresztül elérhető hálózatot.",
    "device.validation.dns_missing": "Adja meg a DNS-kiszolgáló címét.",
    "device.status.ready": "Az eszköz konfigurációja elkészült.",

    "global.refreshing": "Frissítés…",
    "global.read_error": "WireGuard olvasási hiba",
    "global.active_tunnels.one": "{count} aktív alagút",
    "global.active_tunnels.other": "{count} aktív alagút",

    "peer.active_empty": "Az alagút aktív, de nem adott vissza peert.",
    "peer.count.one": "{count} peer",
    "peer.count.other": "{count} peer",
    "peer.no_tunnel_selected": "Nincs kiválasztva alagút.",
})

STRINGS.update({
    "config_editor.window_title": "Konfiguráció szerkesztése — {tunnel}",
    "config_editor.title": "Konfiguráció: {tunnel}",
    "config_editor.description": (
        "Közvetlenül a WireGuard konfigurációs fájlját szerkeszti. "
        "A privát kulcsok láthatók ebben az ablakban."
    ),
    "config_editor.checking": "Konfiguráció ellenőrzése…",
    "config_editor.validate": "Ellenőrzés",
    "config_editor.cancel": "Mégse",
    "config_editor.save": "Mentés",

    "config_editor.unsaved": "Nem mentett módosítások",
    "config_editor.changed": (
        "A konfiguráció megváltozott — futtassa az ellenőrzést."
    ),
    "config_editor.more": " (+{count} további)",

    "config_editor.valid_warning": (
        "A konfiguráció érvényes. Figyelmeztetés: {message}{suffix}"
    ),
    "config_editor.valid": "A konfiguráció érvényes.",

    "config_editor.invalid_title": "Érvénytelen konfiguráció",
    "config_editor.invalid_body": (
        "A konfiguráció hibákat tartalmaz. "
        "Mentés előtt javítsa ki őket."
    ),

    "config_editor.discard_title": "Nem mentett módosítások",
    "config_editor.discard_body": (
        "A konfiguráció nem mentett módosításokat tartalmaz.\n\n"
        "Biztosan elveti őket?"
    ),
    "config_editor.discard": "Elvetés",
    "config_editor.keep_editing": "Mégse",
})

STRINGS.update({
    "qr.window_title": "WireGuard-konfiguráció",
    "qr.heading": "Olvassa be a kódot a WireGuard alkalmazásban",
    "qr.help": (
        "iPaden vagy iPhone-on nyissa meg a WireGuard alkalmazást, válassza az "
        "„Add a Tunnel” → „Create from QR Code” lehetőséget, majd olvassa be a kódot."
    ),
    "qr.warning": (
        "Ez a kód tartalmazza a konfiguráció privát kulcsát. "
        "Kezelje úgy, mint egy jelszót."
    ),
    "qr.done": "Kész",
})

STRINGS.update({
    "peer_card.show_qr": "QR megjelenítése",
    "peer_card.export": 'Konfiguráció exportálása',
    "peer_card.edit_peer": 'Edit peer',
    "peer_card.copy_public_key": 'Copy PublicKey',
    "peer_card.edit_peer_description": 'Edit the WireGuard parameters for this peer.',
    "peer_card.peer_not_found": "Peer was not found in the tunnel configuration.",
    "peer_card.revoke": 'Hozzáférés visszavonása',
    "peer_card.revoke_confirm": 'Visszavonja „{name}” hozzáférését?',
    "peer_card.rename": 'Átnevezés',
    "peer_card.rename_prompt": 'Új eszköznév:',
    "peer_card.endpoint": "VÉGPONT",
    "peer_card.allowed_ips": "ENGEDÉLYEZETT IP-K",
    "peer_card.public_key": "NYILVÁNOS KULCS",
    "peer_card.handshake": "HANDSHAKE",

    "peer_card.no_handshake": "Nincs handshake",
    "peer_card.connected": "CSATLAKOZVA",
    "peer_card.inactive": "INAKTÍV",
    "peer_card.revoked": 'HOZZÁFÉRÉS VISSZAVONVA',
    "peer_card.status_no_handshake": "NINCS HANDSHAKE",
    "peer_card.tunnel_disconnected": 'ALAGÚT LEVÁLASZTVA',

    "peer_card.seconds_ago": "{count} mp-cel ezelőtt",
    "peer_card.minutes_ago": "{count} perccel ezelőtt",
    "peer_card.hours_ago": "{count} órával ezelőtt",
    "peer_card.days_ago": "{count} nappal ezelőtt",

    "peer_card.rx": "RX",
    "peer_card.tx": "TX",
})

STRINGS.update({
    "editor.no_changes_title": "Nincs módosítás",
    "editor.no_changes_body": "A konfiguráció nem változott.",

    "editor.active_title": "Aktív alagút",
    "editor.active_text": "A(z) „{tunnel}” alagút aktív.",
    "editor.active_info": (
        "A konfiguráció módosításainak érvénybe lépéséhez "
        "újra kell indítani az alagutat."
    ),
    "editor.save_only": "Mentés újraindítás nélkül",
    "editor.save_restart": "Mentés és újraindítás",
    "editor.cancel": "Mégse",

    "editor.restart_success_title": "Alagút újraindítva",
    "editor.restart_success_body": (
        "A konfiguráció mentve lett, és az alagút újraindult."
    ),
    "editor.previous_backup": (
        "\n\nAz előző konfiguráció biztonsági mentése:\n{path}"
    ),

    "editor.restart_failed_title": "Az alagút újraindítása sikertelen",
    "editor.restart_failed_body": (
        "A konfiguráció mentve lett, de az alagutat nem sikerült újraindítani."
    ),
    "editor.restore_previous": "Előző konfiguráció visszaállítása",
    "editor.close": "Bezárás",

    "editor.restore_failed_title": "A konfiguráció visszaállítása sikertelen",

    "editor.restored_title": "Konfiguráció visszaállítva",
    "editor.restored_body": "Az előző konfiguráció vissza lett állítva.",
    "editor.recovery_backup": (
        "\n\nA most visszavont konfigurációról szintén készült "
        "biztonsági mentés:\n{path}"
    ),
    "editor.retry_restart": (
        "\n\nMegpróbálja újraindítani az alagutat még egyszer?"
    ),

    "editor.still_down_title": "Az alagút továbbra sem érhető el",
    "editor.still_down_body": (
        "Az előző konfiguráció vissza lett állítva, de az alagút "
        "újraindítása továbbra is sikertelen.\n\n{error}"
    ),
    "editor.restored_restarted_body": (
        "Az előző konfiguráció vissza lett állítva, és az alagút újraindult."
    ),

    "editor.saved_title": "Konfiguráció mentve",
    "editor.saved_body": "A konfiguráció mentve lett.",
    "editor.backup_created": "\n\nBiztonsági mentés létrehozva:\n{path}",
    "editor.restart_pending": (
        "\n\nAz alagút továbbra is az előző konfigurációval működik. "
        "A módosítások az újraindítás után lépnek érvénybe."
    ),
})

STRINGS.update({
    "tunnel.disconnected_status": "○ LEVÁLASZTVA",
    "metric.handshake_title": "Handshake",
    "metric.handshake_description": "Utolsó peer-aktivitás",
    "peer.section_title": "PEERS",
    "peer.connect_button": "Csatlakozás",
    "peer.zero": "0 peer",

    "context.undo": "Visszavonás",
    "context.redo": "Újra",
    "context.cut": "Kivágás",
    "context.copy": "Másolás",
    "context.paste": "Beillesztés",
    "context.delete": "Törlés",
    "context.select_all": "Összes kijelölése",
})

STRINGS.update({
    "actions.name_empty": "Az alagút neve nem lehet üres.",
    "actions.name_invalid": (
        "Érvénytelen alagútnév.\n\n"
        "Csak betűk, számok és a következő karakterek engedélyezettek: _ . -\n"
        "Maximális hossz: 15 karakter."
    ),
    "actions.name_exists": "A(z) „{name}” alagút már létezik.",

    "actions.created_title": "Alagút létrehozva",
    "actions.created_body": "A(z) „{name}” alagút létrejött.",

    "actions.device_add_failed_title": "Az eszközt nem sikerült hozzáadni",

    "actions.delete_title": "Alagút törlése",
    "actions.delete_active_body": (
        "Aktív alagút nem törölhető.\n\n"
        "Először bontsa a kapcsolatot."
    ),
    "actions.delete_confirm_body": (
        "Biztosan törölni szeretné a(z) „{tunnel}” alagutat?\n\n"
        "A konfigurációs fájl törlésre kerül a /etc/wireguard könyvtárból."
    ),

    "actions.deleted_title": "Alagút törölve",
    "actions.deleted_body": "A(z) „{tunnel}” alagút törölve lett.",
})

STRINGS.update({
    'validation.tunnel_name': 'Az alagút neve csak betűket, számokat, pontokat, aláhúzásjeleket és kötőjeleket tartalmazhat, és 1–15 karakter hosszú lehet.',
    'validation.interface_private_key_missing': 'Hiányzik az interfész privát kulcsa.',
    'validation.interface_private_key_invalid': 'A privát kulcs nem érvényes 32 bájtos WireGuard Base64-kulcs.',
    'validation.interface_address_missing': 'Az interfészhez nincs IP-cím konfigurálva.',
    'validation.interface_address_invalid': 'Érvénytelen interfészcím: {address}',
    'validation.interface_dns_invalid': 'Érvénytelen DNS-kiszolgáló: {dns}',
    'validation.interface_listen_port': 'A ListenPort értékének 1 és 65535 közötti számnak kell lennie.',
    'validation.interface_mtu': 'Az MTU értékének 576 és 65535 közötti számnak kell lennie.',
    'validation.peer_public_key_missing': 'Peer {peer}: hiányzik a nyilvános kulcs.',
    'validation.peer_public_key_invalid': 'Peer {peer}: a nyilvános kulcs formátuma érvénytelen.',
    'validation.peer_preshared_key_invalid': 'Peer {peer}: a PresharedKey formátuma érvénytelen.',
    'validation.peer_allowed_missing': 'Peer {peer}: hiányzik az AllowedIPs.',
    'validation.peer_allowed_invalid': 'Peer {peer}: érvénytelen AllowedIPs: {value}',
    'validation.peer_endpoint_invalid': 'Peer {peer}: az endpoint formátuma host:port vagy [IPv6]:port kell legyen.',
    'validation.peer_keepalive_invalid': 'Peer {peer}: a PersistentKeepalive értékének 0 és 65535 közötti számnak kell lennie.',
    'parser.interface_duplicate': 'A konfiguráció csak egy [Interface] szakaszt tartalmazhat.',
    'parser.interface_before_peer': 'Az [Interface] szakasznak a [Peer] szakaszok előtt kell szerepelnie.',
    'parser.peer_before_interface': 'A [Peer] szakasz nem szerepelhet az [Interface] szakasz előtt.',
    'parser.unknown_section': 'Ismeretlen szakasz: [{section}].',
    'parser.option_outside_section': 'Az opció egy szakaszon kívül található.',
    'parser.interface_missing': 'Hiányzik a kötelező [Interface] szakasz.',
    'parser.section_header_invalid': 'Érvénytelen szakaszfejléc.',
    'parser.section_name_empty': 'A szakasz neve üres.',
    'parser.option_expected': 'Kulcs = Érték formátumú opció szükséges.',
    'parser.option_name_empty': 'Az opció neve üres.',
    'parser.line_error': '{line}. sor: {message}',
})

STRINGS.update({
    'backend.invalid_tunnel_name': 'Érvénytelen alagútnév.',
    'backend.timeout': 'Az engedélyezés vagy a művelet túllépte az időkorlátot.',
    'backend.pkexec_missing': 'A pkexec program nem található.',
    'backend.authorization_cancelled': 'Az engedélyezést megszakították.',
    'backend.authorization_failed': 'Az engedélyezés sikertelen.',
    'backend.helper_no_response': 'A segédprogram nem adott vissza választ.',
    'backend.helper_invalid_json': 'A segédprogram érvénytelen választ adott vissza.',
    'backend.helper_invalid_format': 'A segédprogram érvénytelen formátumú választ adott vissza.',
    'backend.operation_failed': 'A művelet sikertelen.',
    'backend.invalid_tunnel_list': 'A segédprogram érvénytelen alagútlistát adott vissza.',
    'backend.invalid_snapshot': 'A segédprogram érvénytelen pillanatképet adott vissza.',
    'backend.config_missing': 'A segédprogram nem adott vissza konfigurációs tartalmat.',
    'backend.private_key_generate_failed': 'Nem sikerült létrehozni a WireGuard privát kulcsát.',
    'backend.genkey_failed': 'A wg genkey parancs sikertelen.',
    'backend.genkey_empty': 'A wg genkey üres kulcsot adott vissza.',
    'backend.private_key_empty': 'A privát kulcs nem lehet üres.',
    'backend.public_key_generate_failed': 'Nem sikerült előállítani a nyilvános kulcsot.',
    'backend.pubkey_failed': 'A wg pubkey parancs sikertelen.',
    'backend.pubkey_empty': 'A wg pubkey üres kulcsot adott vissza.',
    'backend.config_empty': 'A konfiguráció nem lehet üres.',
    'backend.config_nul': 'A konfiguráció tiltott NUL karaktert tartalmaz.',
    'backend.invalid_backup_name': 'Érvénytelen biztonsági mentési fájlnév.',
    'client_store.client_exists': 'A(z) „{name}” kliens már mentve van.',
    'provisioning.server_private_key_missing': 'A kiszolgáló konfigurációja nem tartalmaz PrivateKey értéket.',
    'serializer.unsupported_line_type': 'Nem támogatott sortípus: {kind}',
    'error.with_detail': '{message}\n\nRészletek: {detail}',
})
