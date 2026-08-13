STRINGS = {
    "language.name": "Hrvatski",

    "app.subtitle": "Sigurno upravljanje tunelima",
    "app.checking": "Provjera…",
    "global.no_active_tunnels": "○ Nema aktivnih tunela",

    "sidebar.tunnels": "TUNELI",
    "sidebar.add_tunnel": "+ Dodaj tunel",
    "sidebar.refresh": "Osvježi",

    "tunnel.active": "● SUČELJE AKTIVNO",
    "tunnel.active_description": "WireGuard sučelje je aktivno.",
    "tunnel.disconnected": "○ ODSPojENO",
    "tunnel.disconnected_description": "Tunel je trenutačno isključen.",
    "tunnel.select": "Odaberite tunel",
    "tunnel.select_help": "Odaberite tunel s popisa lijevo.",
    "tunnel.connect": "Poveži",
    "tunnel.disconnect": "Odspoji",
    "tunnel.card_active": "Aktivno",
    "tunnel.card_disconnected": "Odspojeno",
    "tunnel.edit": "Uredi konfiguraciju",
    "tunnel.delete": "Izbriši tunel",

    "metric.address_title": "Adresa",
    "metric.handshake_title": "Handshake",
    "metric.rx_title": "Primljeno",
    "metric.tx_title": "Poslano",

    "metric.address": "Adresa sučelja",
    "metric.handshake": "Posljednja aktivnost peerova",
    "metric.rx": "Primljeni podaci",
    "metric.tx": "Poslani podaci",

    "peer.heading": "PEERS",
    "peer.add_device": "+ Dodaj uređaj",
    "peer.connect_hint": (
        "Povežite tunel za prikaz informacija o peerovima."
    ),
}

STRINGS.update({
    "add_tunnel.title": "Dodaj tunel",
    "add_tunnel.prompt": "Naziv novog tunela:",
    "add_tunnel.ok": "OK",
    "add_tunnel.cancel": "Odustani",

    "wizard.window_title": "Novi tunel — {name}",
    "wizard.title": "Postavi novi tunel",
    "wizard.description": (
        "Unesite osnovne podatke. Binary Link Armor pripremit će "
        "WireGuard konfiguraciju za vas."
    ),

    "wizard.interface.title": "Ovaj uređaj",
    "wizard.interface.help": (
        "Ovo je adresa koju će ovaj uređaj koristiti unutar VPN-a. "
        "Obično je dobivate od VPN administratora ili iz konfiguracije poslužitelja."
    ),
    "wizard.address.title": "VPN adresa ovog uređaja",
    "wizard.address.placeholder": "npr. 10.10.0.2/24",
    "wizard.address.help": (
        "Ovo nije adresa VPN poslužitelja. To je privatna adresa dodijeljena "
        "ovom uređaju unutar tunela."
    ),

    "wizard.dns_mode.title": "Koji DNS koristiti?",
    "wizard.dns_mode.system": "Koristi sistemski DNS",
    "wizard.dns_mode.custom": "Koristi vlastiti DNS",
    "wizard.dns_mode.system_help": (
        "Najjednostavniji izbor. Sustav će zadržati trenutne DNS postavke."
    ),
    "wizard.dns_mode.custom_help": (
        "Tunel će koristiti DNS poslužitelj koji navedete."
    ),
    "wizard.dns.title": "Vlastiti DNS poslužitelj",
    "wizard.dns.placeholder": "npr. 1.1.1.1",
    "wizard.dns.help": (
        "Unesite adresu DNS poslužitelja koji se koristi dok je tunel aktivan."
    ),

    "wizard.peer.title": "Udaljena strana",
    "wizard.peer.help": (
        "To je WireGuard poslužitelj ili drugi uređaj s kojim želite uspostaviti vezu."
    ),
    "wizard.public_key.title": "Javni ključ poslužitelja / udaljenog uređaja",
    "wizard.public_key.placeholder": "zalijepite WireGuard ključ od 44 znaka",
    "wizard.public_key.help": (
        "Potreban vam je javni ključ uređaja na koji se želite spojiti. "
        "Obično ga dobivate od VPN administratora ili iz konfiguracije poslužitelja."
    ),
    "wizard.endpoint.title": "Adresa poslužitelja",
    "wizard.endpoint.placeholder": "npr. vpn.example.com:51820",
    "wizard.endpoint.help": (
        "Unesite naziv hosta ili IP adresu poslužitelja i WireGuard port."
    ),

    "wizard.routing.title": "Što treba prolaziti kroz VPN?",
    "wizard.routing.remote": "Samo odabrana mreža",
    "wizard.routing.full": "Sav internetski promet",
    "wizard.routing.custom": "Prilagođene postavke",
    "wizard.routing.remote_help": (
        "Najčešći izbor. Internet radi normalno, a samo promet prema odabranoj mreži "
        "prolazi kroz VPN."
    ),
    "wizard.routing.full_help": (
        "Sav IPv4 i IPv6 promet bit će usmjeren kroz VPN."
    ),
    "wizard.routing.custom_help": "Način rada za napredne korisnike.",

    "wizard.allowed.title": "Udaljena mreža",
    "wizard.allowed.placeholder": "npr. 10.10.0.0/24",
    "wizard.allowed.custom_placeholder": "npr. 10.10.0.0/24, 172.16.0.0/16",
    "wizard.allowed.help": (
        "Unesite mrežu dostupnu s druge strane tunela."
    ),
    "wizard.allowed.custom_help": (
        "Unesite jednu ili više mreža odvojenih zarezima."
    ),

    "wizard.keepalive.title": "Održavaj vezu iza usmjerivača/NAT-a",
    "wizard.keepalive.help": (
        "Preporučeno za prijenosna računala, kućne mreže i mobilne uređaje. "
        "Binary Link Armor koristit će vrijednost od 25 sekundi."
    ),

    "wizard.advanced": "Napredni način",
    "wizard.cancel": "Odustani",
    "wizard.create": "Stvori tunel",

    "wizard.validation.public_key": (
        "Javni ključ mora biti valjani WireGuard ključ od 44 znaka."
    ),
    "wizard.validation.endpoint": (
        "Unesite adresu s portom, npr. vpn.example.com:51820."
    ),
    "wizard.validation.allowed": (
        "Unesite valjanu adresu ili mrežu, npr. 10.10.0.0/24."
    ),
    "wizard.validation.keepalive": "Unesite broj sekundi između 0 i 65535.",
    "wizard.validation.public_key_ok": "Javni ključ izgleda valjano.",
    "wizard.validation.endpoint_ok": "Adresa poslužitelja izgleda valjano.",
    "wizard.validation.address_missing": (
        "Unesite VPN adresu ovog uređaja, npr. 10.10.0.2/24."
    ),
    "wizard.validation.endpoint_missing": (
        "Unesite adresu i port poslužitelja, npr. vpn.example.com:51820."
    ),
    "wizard.validation.network_missing": (
        "Unesite mrežu dostupnu putem VPN-a, npr. 10.10.0.0/24."
    ),
    "wizard.validation.dns_missing": (
        "Unesite adresu DNS poslužitelja, npr. 1.1.1.1."
    ),

    "wizard.status.errors": "Ispunite ili ispravite označena polja.",
    "wizard.status.warnings": (
        "Konfiguracija se može stvoriti, ali provjerite upozorenja."
    ),
    "wizard.status.ready": "Konfiguracija je spremna.",

    "wizard.advanced_title": "Novi tunel — {name} — napredni način",
})

STRINGS.update({
    "device.window_title": "Dodaj uređaj — {tunnel}",
    "device.title": "Dodaj uređaj",
    "device.description": (
        "Stvorite novog peera za tunel „{tunnel}“. Binary Link Armor "
        "generirat će ključeve i QR konfiguraciju."
    ),
    "device.name.title": "Naziv uređaja",
    "device.name.placeholder": "npr. client-device",
    "device.name.help": (
        "Binary Link Armor koristit će ovaj naziv za identifikaciju uređaja."
    ),
    "device.address.title": "VPN adresa uređaja",
    "device.address.placeholder": "npr. 10.99.0.3/32",
    "device.address.help": (
        "Jedinstvena adresa ovog uređaja unutar WireGuard tunela."
    ),
    "device.endpoint.title": "Endpoint poslužitelja",
    "device.endpoint.placeholder": "npr. 192.168.0.150:51820",
    "device.endpoint.help": (
        "Adresa na kojoj uređaj može dosegnuti ovaj WireGuard tunel."
    ),
    "device.routing.title": "Što treba prolaziti kroz VPN?",
    "device.routing.remote": "Samo mreža ovog tunela",
    "device.routing.full": "Sav internetski promet",
    "device.routing.custom": "Prilagođene postavke",
    "device.routing.default_help": (
        "Najsigurniji izbor za pristup uređajima u VPN mreži."
    ),
    "device.routing.remote_help": (
        "Kroz VPN će prolaziti samo promet prema navedenoj mreži."
    ),
    "device.routing.full_help": (
        "Sav IPv4 i IPv6 promet uređaja bit će usmjeren kroz VPN."
    ),
    "device.routing.custom_help": (
        "Možete unijeti više mreža odvojenih zarezima."
    ),
    "device.allowed.title": "Mreže dostupne putem VPN-a",
    "device.allowed.placeholder": "npr. 10.99.0.0/24",
    "device.allowed.help": (
        "Unesite jednu ili više mreža odvojenih zarezima."
    ),
    "device.dns.title": "DNS",
    "device.dns.system": "Ne mijenjaj DNS",
    "device.dns.custom": "Vlastiti DNS",
    "device.dns_server.title": "DNS poslužitelj",
    "device.dns_server.placeholder": "npr. 1.1.1.1",
    "device.dns_server.help": (
        "Opcionalni DNS koji se koristi tijekom povezivanja kroz ovaj tunel."
    ),
    "device.keepalive.title": "Održavaj vezu iza NAT-a",
    "device.keepalive.help": (
        "Preporučeno za iPhone, iPad, prijenosna računala i mobilne uređaje. Vrijednost: 25 s."
    ),
    "device.cancel": "Odustani",
    "device.create": "Stvori uređaj",
    "device.validation.name_missing": "Unesite naziv uređaja.",
    "device.validation.address_missing": "Unesite VPN adresu uređaja.",
    "device.validation.address_invalid": "Adresa uređaja nije valjana.",
    "device.validation.endpoint_missing": "Unesite endpoint poslužitelja.",
    "device.validation.endpoint_port": "Endpoint mora sadržavati port.",
    "device.validation.network_missing": "Unesite mrežu dostupnu putem VPN-a.",
    "device.validation.dns_missing": "Unesite adresu DNS poslužitelja.",
    "device.status.ready": "Konfiguracija uređaja je spremna.",

    "global.refreshing": "Osvježavanje…",
    "global.read_error": "Pogreška pri čitanju WireGuarda",
    "global.active_tunnels.one": "{count} aktivan tunel",
    "global.active_tunnels.other": "{count} aktivnih tunela",

    "peer.active_empty": "Tunel je aktivan, ali nije vratio nijednog peera.",
    "peer.count.one": "{count} peer",
    "peer.count.other": "{count} peerova",
    "peer.no_tunnel_selected": "Nije odabran nijedan tunel.",
})

STRINGS.update({
    "config_editor.window_title": "Uredi konfiguraciju — {tunnel}",
    "config_editor.title": "Konfiguracija: {tunnel}",
    "config_editor.description": (
        "Izravno uređujete WireGuard konfiguracijsku datoteku. "
        "Privatni ključevi vidljivi su u ovom prozoru."
    ),
    "config_editor.checking": "Provjera konfiguracije…",
    "config_editor.validate": "Provjeri",
    "config_editor.cancel": "Odustani",
    "config_editor.save": "Spremi",

    "config_editor.unsaved": "Nespremljene promjene",
    "config_editor.changed": (
        "Konfiguracija je promijenjena — pokrenite provjeru."
    ),
    "config_editor.more": " (+još {count})",

    "config_editor.valid_warning": (
        "Konfiguracija je valjana. Upozorenje: {message}{suffix}"
    ),
    "config_editor.valid": "Konfiguracija je valjana.",

    "config_editor.invalid_title": "Nevaljana konfiguracija",
    "config_editor.invalid_body": (
        "Konfiguracija sadrži pogreške. "
        "Ispravite ih prije spremanja."
    ),

    "config_editor.discard_title": "Nespremljene promjene",
    "config_editor.discard_body": (
        "Konfiguracija sadrži nespremljene promjene.\n\n"
        "Jeste li sigurni da ih želite odbaciti?"
    ),
    "config_editor.discard": "Odbaci",
    "config_editor.keep_editing": "Odustani",
})

STRINGS.update({
    "qr.window_title": "WireGuard konfiguracija",
    "qr.heading": "Skenirajte kod u aplikaciji WireGuard",
    "qr.help": (
        "Na iPadu ili iPhoneu otvorite WireGuard, odaberite "
        "„Add a Tunnel“ → „Create from QR Code“ i skenirajte kod."
    ),
    "qr.warning": (
        "Ovaj kod sadrži privatni ključ konfiguracije. "
        "Tretirajte ga kao lozinku."
    ),
    "qr.done": "Gotovo",
})

STRINGS.update({
    "peer_card.show_qr": "Prikaži QR",
    "peer_card.export": 'Izvezi konfiguraciju',
    "peer_card.edit_peer": 'Edit peer',
    "peer_card.copy_public_key": 'Copy PublicKey',
    "peer_card.edit_peer_description": 'Edit the WireGuard parameters for this peer.',
    "peer_card.peer_not_found": "Peer was not found in the tunnel configuration.",
    "peer_card.revoke": 'Opozovi pristup',
    "peer_card.revoke_confirm": 'Opozvati pristup uređaju „{name}”?',
    "peer_card.rename": 'Preimenuj',
    "peer_card.rename_prompt": 'Novi naziv uređaja:',
    "peer_card.endpoint": "KRAJNJA TOČKA",
    "peer_card.allowed_ips": "DOPUŠTENE IP ADRESE",
    "peer_card.public_key": "JAVNI KLJUČ",
    "peer_card.handshake": "HANDSHAKE",

    "peer_card.no_handshake": "Nema handshakea",
    "peer_card.connected": "POVEZANO",
    "peer_card.inactive": "NEAKTIVNO",
    "peer_card.revoked": 'PRISTUP OPOZVAN',
    "peer_card.status_no_handshake": "NEMA HANDSHAKEA",
    "peer_card.tunnel_disconnected": 'TUNEL ODVOJEN',

    "peer_card.seconds_ago": "prije {count} s",
    "peer_card.minutes_ago": "prije {count} min",
    "peer_card.hours_ago": "prije {count} h",
    "peer_card.days_ago": "prije {count} d",

    "peer_card.rx": "RX",
    "peer_card.tx": "TX",
})

STRINGS.update({
    "editor.no_changes_title": "Nema promjena",
    "editor.no_changes_body": "Konfiguracija nije promijenjena.",

    "editor.active_title": "Aktivan tunel",
    "editor.active_text": "Tunel „{tunnel}” je aktivan.",
    "editor.active_info": (
        "Tunel je potrebno ponovno pokrenuti kako bi promjene "
        "konfiguracije stupile na snagu."
    ),
    "editor.save_only": "Spremi bez ponovnog pokretanja",
    "editor.save_restart": "Spremi i ponovno pokreni",
    "editor.cancel": "Odustani",

    "editor.restart_success_title": "Tunel ponovno pokrenut",
    "editor.restart_success_body": (
        "Konfiguracija je spremljena i tunel je ponovno pokrenut."
    ),
    "editor.previous_backup": (
        "\n\nSigurnosna kopija prethodne konfiguracije:\n{path}"
    ),

    "editor.restart_failed_title": "Ponovno pokretanje tunela nije uspjelo",
    "editor.restart_failed_body": (
        "Konfiguracija je spremljena, ali tunel nije moguće ponovno pokrenuti."
    ),
    "editor.restore_previous": "Vrati prethodnu konfiguraciju",
    "editor.close": "Zatvori",

    "editor.restore_failed_title": "Konfiguraciju nije moguće vratiti",

    "editor.restored_title": "Konfiguracija vraćena",
    "editor.restored_body": "Prethodna konfiguracija je vraćena.",
    "editor.recovery_backup": (
        "\n\nKonfiguracija koja je upravo poništena također je spremljena "
        "kao sigurnosna kopija:\n{path}"
    ),
    "editor.retry_restart": (
        "\n\nŽelite li ponovno pokušati pokrenuti tunel?"
    ),

    "editor.still_down_title": "Tunel i dalje nije dostupan",
    "editor.still_down_body": (
        "Prethodna konfiguracija je vraćena, ali ponovno pokretanje "
        "tunela i dalje nije uspjelo.\n\n{error}"
    ),
    "editor.restored_restarted_body": (
        "Prethodna konfiguracija je vraćena i tunel je ponovno pokrenut."
    ),

    "editor.saved_title": "Konfiguracija spremljena",
    "editor.saved_body": "Konfiguracija je spremljena.",
    "editor.backup_created": "\n\nSigurnosna kopija stvorena:\n{path}",
    "editor.restart_pending": (
        "\n\nTunel i dalje koristi prethodnu konfiguraciju. "
        "Promjene će stupiti na snagu nakon ponovnog pokretanja."
    ),
})

STRINGS.update({
    "tunnel.disconnected_status": "○ ODSPJENO",
    "metric.handshake_title": "Handshake",
    "metric.handshake_description": "Posljednja aktivnost peera",
    "peer.section_title": "PEERS",
    "peer.connect_button": "Poveži",
    "peer.zero": "0 peerova",

    "context.undo": "Poništi",
    "context.redo": "Ponovi",
    "context.cut": "Izreži",
    "context.copy": "Kopiraj",
    "context.paste": "Zalijepi",
    "context.delete": "Izbriši",
    "context.select_all": "Odaberi sve",
})

STRINGS.update({
    "actions.name_empty": "Naziv tunela ne može biti prazan.",
    "actions.name_invalid": (
        "Neispravan naziv tunela.\n\n"
        "Dopuštena su samo slova, brojevi i sljedeći znakovi: _ . -\n"
        "Maksimalna duljina: 15 znakova."
    ),
    "actions.name_exists": "Tunel „{name}” već postoji.",

    "actions.created_title": "Tunel stvoren",
    "actions.created_body": "Tunel „{name}” je stvoren.",

    "actions.device_add_failed_title": "Uređaj nije moguće dodati",

    "actions.delete_title": "Izbriši tunel",
    "actions.delete_active_body": (
        "Aktivan tunel nije moguće izbrisati.\n\n"
        "Najprije ga odspojite."
    ),
    "actions.delete_confirm_body": (
        "Jeste li sigurni da želite izbrisati tunel „{tunnel}”?\n\n"
        "Konfiguracijska datoteka bit će uklonjena iz /etc/wireguard."
    ),

    "actions.deleted_title": "Tunel izbrisan",
    "actions.deleted_body": "Tunel „{tunnel}” je izbrisan.",
})

STRINGS.update({
    'validation.tunnel_name': 'Naziv tunela može sadržavati samo slova, brojeve, točke, podvlake i crtice te mora imati od 1 do 15 znakova.',
    'validation.interface_private_key_missing': 'Nedostaje privatni ključ sučelja.',
    'validation.interface_private_key_invalid': 'Privatni ključ nije valjan 32-bajtni WireGuard Base64 ključ.',
    'validation.interface_address_missing': 'Sučelje nema konfiguriranu IP adresu.',
    'validation.interface_address_invalid': 'Neispravna adresa sučelja: {address}',
    'validation.interface_dns_invalid': 'Neispravan DNS poslužitelj: {dns}',
    'validation.interface_listen_port': 'ListenPort mora biti broj od 1 do 65535.',
    'validation.interface_mtu': 'MTU mora biti broj od 576 do 65535.',
    'validation.peer_public_key_missing': 'Peer {peer}: nedostaje javni ključ.',
    'validation.peer_public_key_invalid': 'Peer {peer}: javni ključ ima neispravan format.',
    'validation.peer_preshared_key_invalid': 'Peer {peer}: PresharedKey ima neispravan format.',
    'validation.peer_allowed_missing': 'Peer {peer}: nedostaje AllowedIPs.',
    'validation.peer_allowed_invalid': 'Peer {peer}: neispravan AllowedIPs: {value}',
    'validation.peer_endpoint_invalid': 'Peer {peer}: endpoint mora imati format host:port ili [IPv6]:port.',
    'validation.peer_keepalive_invalid': 'Peer {peer}: PersistentKeepalive mora biti broj od 0 do 65535.',
    'parser.interface_duplicate': 'Konfiguracija može sadržavati samo jednu sekciju [Interface].',
    'parser.interface_before_peer': 'Sekcija [Interface] mora biti prije sekcija [Peer].',
    'parser.peer_before_interface': 'Sekcija [Peer] ne može biti prije sekcije [Interface].',
    'parser.unknown_section': 'Nepoznata sekcija [{section}].',
    'parser.option_outside_section': 'Opcija se nalazi izvan sekcije.',
    'parser.interface_missing': 'Nedostaje obavezna sekcija [Interface].',
    'parser.section_header_invalid': 'Neispravno zaglavlje sekcije.',
    'parser.section_name_empty': 'Naziv sekcije je prazan.',
    'parser.option_expected': 'Očekivana je opcija u formatu Ključ = Vrijednost.',
    'parser.option_name_empty': 'Naziv opcije je prazan.',
    'parser.line_error': 'Redak {line}: {message}',
})

STRINGS.update({
    'backend.invalid_tunnel_name': 'Neispravan naziv tunela.',
    'backend.timeout': 'Autorizacija ili operacija prekoračila je vremensko ograničenje.',
    'backend.pkexec_missing': 'Program pkexec nije pronađen.',
    'backend.authorization_cancelled': 'Autorizacija je otkazana.',
    'backend.authorization_failed': 'Autorizacija nije uspjela.',
    'backend.helper_no_response': 'Pomoćni program nije vratio odgovor.',
    'backend.helper_invalid_json': 'Pomoćni program vratio je neispravan odgovor.',
    'backend.helper_invalid_format': 'Pomoćni program vratio je odgovor u neispravnom formatu.',
    'backend.operation_failed': 'Operacija nije uspjela.',
    'backend.invalid_tunnel_list': 'Pomoćni program vratio je neispravan popis tunela.',
    'backend.invalid_snapshot': 'Pomoćni program vratio je neispravan snapshot.',
    'backend.config_missing': 'Pomoćni program nije vratio sadržaj konfiguracije.',
    'backend.private_key_generate_failed': 'Nije moguće generirati privatni WireGuard ključ.',
    'backend.genkey_failed': 'Naredba wg genkey nije uspjela.',
    'backend.genkey_empty': 'wg genkey vratio je prazan ključ.',
    'backend.private_key_empty': 'Privatni ključ ne smije biti prazan.',
    'backend.public_key_generate_failed': 'Nije moguće izvesti javni ključ.',
    'backend.pubkey_failed': 'Naredba wg pubkey nije uspjela.',
    'backend.pubkey_empty': 'wg pubkey vratio je prazan ključ.',
    'backend.config_empty': 'Konfiguracija ne smije biti prazna.',
    'backend.config_nul': 'Konfiguracija sadrži zabranjeni znak NUL.',
    'backend.invalid_backup_name': 'Neispravan naziv datoteke sigurnosne kopije.',
    'client_store.client_exists': 'Klijent „{name}” već je spremljen.',
    'provisioning.server_private_key_missing': 'Konfiguracija poslužitelja ne sadrži PrivateKey.',
    'serializer.unsupported_line_type': 'Nepodržana vrsta retka: {kind}',
    'error.with_detail': '{message}\n\nPojedinosti: {detail}',
})
