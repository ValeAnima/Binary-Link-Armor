STRINGS = {
    "language.name": "Slovenščina",

    "app.subtitle": "Varno upravljanje tuneli",
    "app.checking": "Preverjanje…",
    "global.no_active_tunnels": "○ Ni aktivnih tunelov",

    "sidebar.tunnels": "TUNELI",
    "sidebar.add_tunnel": "+ Dodaj tunel",
    "sidebar.refresh": "Osveži",

    "tunnel.active": "● VMESNIK AKTIVEN",
    "tunnel.active_description": "Vmesnik WireGuard je aktiven.",
    "tunnel.disconnected": "○ PREKINJENO",
    "tunnel.disconnected_description": "Tunel je trenutno izklopljen.",
    "tunnel.select": "Izberite tunel",
    "tunnel.select_help": "Izberite tunel s seznama na levi.",
    "tunnel.connect": "Poveži",
    "tunnel.disconnect": "Prekini",
    "tunnel.card_active": "Aktiven",
    "tunnel.card_disconnected": "Prekinjeno",
    "tunnel.edit": "Uredi konfiguracijo",
    "tunnel.delete": "Izbriši tunel",

    "metric.address_title": "Naslov",
    "metric.handshake_title": "Handshake",
    "metric.rx_title": "Prejeto",
    "metric.tx_title": "Poslano",

    "metric.address": "Naslov vmesnika",
    "metric.handshake": "Zadnja aktivnost peerov",
    "metric.rx": "Prejeti podatki",
    "metric.tx": "Poslani podatki",

    "peer.heading": "PEERS",
    "peer.add_device": "+ Dodaj napravo",
    "peer.connect_hint": (
        "Povežite tunel za prikaz informacij o peerih."
    ),
}

STRINGS.update({
    "add_tunnel.title": "Dodaj tunel",
    "add_tunnel.prompt": "Ime novega tunela:",
    "add_tunnel.ok": "OK",
    "add_tunnel.cancel": "Prekliči",

    "wizard.window_title": "Nov tunel — {name}",
    "wizard.title": "Nastavi nov tunel",
    "wizard.description": (
        "Vnesite osnovne podatke. Binary Link Armor bo pripravil "
        "konfiguracijo WireGuard namesto vas."
    ),

    "wizard.interface.title": "Ta naprava",
    "wizard.interface.help": (
        "To je naslov, ki ga bo naprava uporabljala znotraj VPN-ja. "
        "Običajno ga dobite od skrbnika VPN-ja ali iz konfiguracije strežnika."
    ),
    "wizard.address.title": "VPN-naslov te naprave",
    "wizard.address.placeholder": "npr. 10.10.0.2/24",
    "wizard.address.help": (
        "To ni naslov strežnika VPN. To je zasebni naslov, dodeljen tej napravi znotraj tunela."
    ),

    "wizard.dns_mode.title": "Kateri DNS naj se uporablja?",
    "wizard.dns_mode.system": "Uporabi sistemski DNS",
    "wizard.dns_mode.custom": "Uporabi lasten DNS",
    "wizard.dns_mode.system_help": (
        "Najpreprostejša izbira. Sistem bo ohranil trenutne nastavitve DNS."
    ),
    "wizard.dns_mode.custom_help": (
        "Tunel bo uporabljal DNS-strežnik, ki ga določite."
    ),
    "wizard.dns.title": "Lasten DNS-strežnik",
    "wizard.dns.placeholder": "npr. 1.1.1.1",
    "wizard.dns.help": (
        "Vnesite naslov DNS-strežnika, ki naj se uporablja, ko je tunel aktiven."
    ),

    "wizard.peer.title": "Oddaljena stran",
    "wizard.peer.help": (
        "To je strežnik WireGuard ali druga naprava, s katero želite vzpostaviti povezavo."
    ),
    "wizard.public_key.title": "Javni ključ strežnika / oddaljene naprave",
    "wizard.public_key.placeholder": "prilepite 44-mestni ključ WireGuard",
    "wizard.public_key.help": (
        "Potrebujete javni ključ naprave, s katero se želite povezati. "
        "Običajno ga dobite od skrbnika VPN-ja ali iz konfiguracije strežnika."
    ),
    "wizard.endpoint.title": "Naslov strežnika",
    "wizard.endpoint.placeholder": "npr. vpn.example.com:51820",
    "wizard.endpoint.help": (
        "Vnesite ime gostitelja ali IP-naslov strežnika in vrata WireGuard."
    ),

    "wizard.routing.title": "Kaj naj poteka prek VPN-ja?",
    "wizard.routing.remote": "Samo izbrano omrežje",
    "wizard.routing.full": "Ves internetni promet",
    "wizard.routing.custom": "Nastavitve po meri",
    "wizard.routing.remote_help": (
        "Najpogostejša izbira. Internet deluje normalno, prek VPN-ja pa poteka "
        "samo promet do izbranega omrežja."
    ),
    "wizard.routing.full_help": (
        "Ves promet IPv4 in IPv6 bo usmerjen prek VPN-ja."
    ),
    "wizard.routing.custom_help": "Način za napredne uporabnike.",

    "wizard.allowed.title": "Oddaljeno omrežje",
    "wizard.allowed.placeholder": "npr. 10.10.0.0/24",
    "wizard.allowed.custom_placeholder": "npr. 10.10.0.0/24, 172.16.0.0/16",
    "wizard.allowed.help": (
        "Vnesite omrežje, ki je dostopno na drugi strani tunela."
    ),
    "wizard.allowed.custom_help": (
        "Vnesite eno ali več omrežij, ločenih z vejicami."
    ),

    "wizard.keepalive.title": "Ohranjaj povezavo za usmerjevalnikom/NAT",
    "wizard.keepalive.help": (
        "Priporočeno za prenosnike, domača omrežja in mobilne naprave. "
        "Binary Link Armor bo uporabil vrednost 25 sekund."
    ),

    "wizard.advanced": "Napredni način",
    "wizard.cancel": "Prekliči",
    "wizard.create": "Ustvari tunel",

    "wizard.validation.public_key": (
        "Javni ključ mora biti veljaven 44-mestni ključ WireGuard."
    ),
    "wizard.validation.endpoint": (
        "Vnesite naslov z vrati, npr. vpn.example.com:51820."
    ),
    "wizard.validation.allowed": (
        "Vnesite veljaven naslov ali omrežje, npr. 10.10.0.0/24."
    ),
    "wizard.validation.keepalive": "Vnesite število sekund med 0 in 65535.",
    "wizard.validation.public_key_ok": "Javni ključ je videti veljaven.",
    "wizard.validation.endpoint_ok": "Naslov strežnika je videti veljaven.",
    "wizard.validation.address_missing": (
        "Vnesite VPN-naslov te naprave, npr. 10.10.0.2/24."
    ),
    "wizard.validation.endpoint_missing": (
        "Vnesite naslov in vrata strežnika, npr. vpn.example.com:51820."
    ),
    "wizard.validation.network_missing": (
        "Vnesite omrežje, dostopno prek VPN-ja, npr. 10.10.0.0/24."
    ),
    "wizard.validation.dns_missing": (
        "Vnesite naslov DNS-strežnika, npr. 1.1.1.1."
    ),

    "wizard.status.errors": "Izpolnite ali popravite označena polja.",
    "wizard.status.warnings": (
        "Konfiguracijo je mogoče ustvariti, vendar preverite opozorila."
    ),
    "wizard.status.ready": "Konfiguracija je pripravljena.",

    "wizard.advanced_title": "Nov tunel — {name} — napredni način",
})

STRINGS.update({
    "device.window_title": "Dodaj napravo — {tunnel}",
    "device.title": "Dodaj napravo",
    "device.description": (
        "Ustvarite novega peera za tunel »{tunnel}«. Binary Link Armor "
        "bo ustvaril ključe in QR-konfiguracijo."
    ),
    "device.name.title": "Ime naprave",
    "device.name.placeholder": "npr. client-device",
    "device.name.help": (
        "Binary Link Armor bo to ime uporabil za prepoznavanje naprave."
    ),
    "device.address.title": "VPN-naslov naprave",
    "device.address.placeholder": "npr. 10.99.0.3/32",
    "device.address.help": (
        "Edinstven naslov te naprave znotraj tunela WireGuard."
    ),
    "device.endpoint.title": "Endpoint strežnika",
    "device.endpoint.placeholder": "npr. 192.168.0.150:51820",
    "device.endpoint.help": (
        "Naslov, na katerem lahko naprava doseže ta tunel WireGuard."
    ),
    "device.routing.title": "Kaj naj poteka prek VPN-ja?",
    "device.routing.remote": "Samo omrežje tega tunela",
    "device.routing.full": "Ves internetni promet",
    "device.routing.custom": "Nastavitve po meri",
    "device.routing.default_help": (
        "Najvarnejša izbira za dostop do naprav v omrežju VPN."
    ),
    "device.routing.remote_help": (
        "Prek VPN-ja bo potekal samo promet do navedenega omrežja."
    ),
    "device.routing.full_help": (
        "Ves promet IPv4 in IPv6 naprave bo usmerjen prek VPN-ja."
    ),
    "device.routing.custom_help": (
        "Vnesete lahko več omrežij, ločenih z vejicami."
    ),
    "device.allowed.title": "Omrežja, dostopna prek VPN-ja",
    "device.allowed.placeholder": "npr. 10.99.0.0/24",
    "device.allowed.help": (
        "Vnesite eno ali več omrežij, ločenih z vejicami."
    ),
    "device.dns.title": "DNS",
    "device.dns.system": "Ne spreminjaj DNS",
    "device.dns.custom": "Lasten DNS",
    "device.dns_server.title": "DNS-strežnik",
    "device.dns_server.placeholder": "npr. 1.1.1.1",
    "device.dns_server.help": (
        "Izbirni DNS, uporabljen med povezavo prek tega tunela."
    ),
    "device.keepalive.title": "Ohranjaj povezavo za NAT-om",
    "device.keepalive.help": (
        "Priporočeno za iPhone, iPad, prenosnike in mobilne naprave. Vrednost: 25 s."
    ),
    "device.cancel": "Prekliči",
    "device.create": "Ustvari napravo",
    "device.validation.name_missing": "Vnesite ime naprave.",
    "device.validation.address_missing": "Vnesite VPN-naslov naprave.",
    "device.validation.address_invalid": "Naslov naprave ni veljaven.",
    "device.validation.endpoint_missing": "Vnesite endpoint strežnika.",
    "device.validation.endpoint_port": "Endpoint mora vsebovati vrata.",
    "device.validation.network_missing": "Vnesite omrežje, dostopno prek VPN-ja.",
    "device.validation.dns_missing": "Vnesite naslov DNS-strežnika.",
    "device.status.ready": "Konfiguracija naprave je pripravljena.",

    "global.refreshing": "Osveževanje…",
    "global.read_error": "Napaka pri branju WireGuarda",
    "global.active_tunnels.one": "{count} aktiven tunel",
    "global.active_tunnels.other": "{count} aktivnih tunelov",

    "peer.active_empty": "Tunel je aktiven, vendar ni vrnil nobenega peera.",
    "peer.count.one": "{count} peer",
    "peer.count.other": "{count} peerov",
    "peer.no_tunnel_selected": "Noben tunel ni izbran.",
})

STRINGS.update({
    "config_editor.window_title": "Uredi konfiguracijo — {tunnel}",
    "config_editor.title": "Konfiguracija: {tunnel}",
    "config_editor.description": (
        "Neposredno urejate konfiguracijsko datoteko WireGuard. "
        "Zasebni ključi so vidni v tem oknu."
    ),
    "config_editor.checking": "Preverjanje konfiguracije…",
    "config_editor.validate": "Preveri",
    "config_editor.cancel": "Prekliči",
    "config_editor.save": "Shrani",

    "config_editor.unsaved": "Neshranjene spremembe",
    "config_editor.changed": (
        "Konfiguracija je bila spremenjena — zaženite preverjanje."
    ),
    "config_editor.more": " (+še {count})",

    "config_editor.valid_warning": (
        "Konfiguracija je veljavna. Opozorilo: {message}{suffix}"
    ),
    "config_editor.valid": "Konfiguracija je veljavna.",

    "config_editor.invalid_title": "Neveljavna konfiguracija",
    "config_editor.invalid_body": (
        "Konfiguracija vsebuje napake. "
        "Pred shranjevanjem jih popravite."
    ),

    "config_editor.discard_title": "Neshranjene spremembe",
    "config_editor.discard_body": (
        "Konfiguracija vsebuje neshranjene spremembe.\n\n"
        "Ali jih res želite zavreči?"
    ),
    "config_editor.discard": "Zavrzi",
    "config_editor.keep_editing": "Prekliči",
})

STRINGS.update({
    "qr.window_title": "Konfiguracija WireGuard",
    "qr.heading": "Skenirajte kodo v aplikaciji WireGuard",
    "qr.help": (
        "Na iPadu ali iPhonu odprite WireGuard, izberite "
        "»Add a Tunnel« → »Create from QR Code« in skenirajte kodo."
    ),
    "qr.warning": (
        "Ta koda vsebuje zasebni ključ konfiguracije. "
        "Obravnavajte ga kot geslo."
    ),
    "qr.done": "Končano",
})

STRINGS.update({
    "peer_card.show_qr": "Prikaži QR",
    "peer_card.export": 'Izvozi konfiguracijo',
    "peer_card.edit_peer": 'Edit peer',
    "peer_card.copy_public_key": 'Copy PublicKey',
    "peer_card.edit_peer_description": 'Edit the WireGuard parameters for this peer.',
    "peer_card.peer_not_found": "Peer was not found in the tunnel configuration.",
    "peer_card.revoke": 'Prekliči dostop',
    "peer_card.revoke_confirm": 'Prekličem dostop za »{name}«?',
    "peer_card.rename": 'Preimenuj',
    "peer_card.rename_prompt": 'Novo ime naprave:',
    "peer_card.endpoint": "KONČNA TOČKA",
    "peer_card.allowed_ips": "DOVOLJENI IP-JI",
    "peer_card.public_key": "JAVNI KLJUČ",
    "peer_card.handshake": "HANDSHAKE",

    "peer_card.no_handshake": "Ni handshakea",
    "peer_card.connected": "POVEZANO",
    "peer_card.inactive": "NEAKTIVNO",
    "peer_card.revoked": 'DOSTOP PREKLICAN',
    "peer_card.status_no_handshake": "NI HANDSHAKEA",
    "peer_card.tunnel_disconnected": 'TUNEL PREKINJEN',

    "peer_card.seconds_ago": "pred {count} s",
    "peer_card.minutes_ago": "pred {count} min",
    "peer_card.hours_ago": "pred {count} h",
    "peer_card.days_ago": "pred {count} d",

    "peer_card.rx": "RX",
    "peer_card.tx": "TX",
})

STRINGS.update({
    "editor.no_changes_title": "Brez sprememb",
    "editor.no_changes_body": "Konfiguracija ni bila spremenjena.",

    "editor.active_title": "Aktiven tunel",
    "editor.active_text": "Tunel »{tunnel}« je aktiven.",
    "editor.active_info": (
        "Tunel je treba znova zagnati, da začnejo spremembe "
        "konfiguracije veljati."
    ),
    "editor.save_only": "Shrani brez ponovnega zagona",
    "editor.save_restart": "Shrani in znova zaženi",
    "editor.cancel": "Prekliči",

    "editor.restart_success_title": "Tunel znova zagnan",
    "editor.restart_success_body": (
        "Konfiguracija je bila shranjena in tunel znova zagnan."
    ),
    "editor.previous_backup": (
        "\n\nVarnostna kopija prejšnje konfiguracije:\n{path}"
    ),

    "editor.restart_failed_title": "Ponovni zagon tunela ni uspel",
    "editor.restart_failed_body": (
        "Konfiguracija je bila shranjena, vendar tunela ni bilo mogoče "
        "znova zagnati."
    ),
    "editor.restore_previous": "Obnovi prejšnjo konfiguracijo",
    "editor.close": "Zapri",

    "editor.restore_failed_title": "Konfiguracije ni bilo mogoče obnoviti",

    "editor.restored_title": "Konfiguracija obnovljena",
    "editor.restored_body": "Prejšnja konfiguracija je bila obnovljena.",
    "editor.recovery_backup": (
        "\n\nKonfiguracija, ki je bila pravkar razveljavljena, je bila "
        "prav tako varnostno kopirana:\n{path}"
    ),
    "editor.retry_restart": (
        "\n\nAli želite znova poskusiti zagnati tunel?"
    ),

    "editor.still_down_title": "Tunel še vedno ni na voljo",
    "editor.still_down_body": (
        "Prejšnja konfiguracija je bila obnovljena, vendar ponovni "
        "zagon tunela še vedno ni uspel.\n\n{error}"
    ),
    "editor.restored_restarted_body": (
        "Prejšnja konfiguracija je bila obnovljena in tunel znova zagnan."
    ),

    "editor.saved_title": "Konfiguracija shranjena",
    "editor.saved_body": "Konfiguracija je bila shranjena.",
    "editor.backup_created": "\n\nVarnostna kopija ustvarjena:\n{path}",
    "editor.restart_pending": (
        "\n\nTunel še vedno uporablja prejšnjo konfiguracijo. "
        "Spremembe bodo začele veljati po ponovnem zagonu."
    ),
})

STRINGS.update({
    "tunnel.disconnected_status": "○ PREKINJENO",
    "metric.handshake_title": "Handshake",
    "metric.handshake_description": "Zadnja aktivnost peera",
    "peer.section_title": "PEERS",
    "peer.connect_button": "Poveži",
    "peer.zero": "0 peerov",

    "context.undo": "Razveljavi",
    "context.redo": "Ponovi",
    "context.cut": "Izreži",
    "context.copy": "Kopiraj",
    "context.paste": "Prilepi",
    "context.delete": "Izbriši",
    "context.select_all": "Izberi vse",
})

STRINGS.update({
    "actions.name_empty": "Ime tunela ne sme biti prazno.",
    "actions.name_invalid": (
        "Neveljavno ime tunela.\n\n"
        "Dovoljene so samo črke, številke in naslednji znaki: _ . -\n"
        "Največja dolžina: 15 znakov."
    ),
    "actions.name_exists": "Tunel »{name}« že obstaja.",

    "actions.created_title": "Tunel ustvarjen",
    "actions.created_body": "Tunel »{name}« je bil ustvarjen.",

    "actions.device_add_failed_title": "Naprave ni bilo mogoče dodati",

    "actions.delete_title": "Izbriši tunel",
    "actions.delete_active_body": (
        "Aktivnega tunela ni mogoče izbrisati.\n\n"
        "Najprej ga prekinite."
    ),
    "actions.delete_confirm_body": (
        "Ali res želite izbrisati tunel »{tunnel}«?\n\n"
        "Konfiguracijska datoteka bo odstranjena iz /etc/wireguard."
    ),

    "actions.deleted_title": "Tunel izbrisan",
    "actions.deleted_body": "Tunel »{tunnel}« je bil izbrisan.",
})

STRINGS.update({
    'validation.tunnel_name': 'Ime tunela lahko vsebuje samo črke, številke, pike, podčrtaje in vezaje ter mora biti dolgo od 1 do 15 znakov.',
    'validation.interface_private_key_missing': 'Manjka zasebni ključ vmesnika.',
    'validation.interface_private_key_invalid': 'Zasebni ključ ni veljaven 32-bajtni ključ WireGuard Base64.',
    'validation.interface_address_missing': 'Vmesnik nima nastavljenega naslova IP.',
    'validation.interface_address_invalid': 'Neveljaven naslov vmesnika: {address}',
    'validation.interface_dns_invalid': 'Neveljaven strežnik DNS: {dns}',
    'validation.interface_listen_port': 'ListenPort mora biti število od 1 do 65535.',
    'validation.interface_mtu': 'MTU mora biti število od 576 do 65535.',
    'validation.peer_public_key_missing': 'Peer {peer}: manjka javni ključ.',
    'validation.peer_public_key_invalid': 'Peer {peer}: javni ključ ima neveljavno obliko.',
    'validation.peer_preshared_key_invalid': 'Peer {peer}: PresharedKey ima neveljavno obliko.',
    'validation.peer_allowed_missing': 'Peer {peer}: manjka AllowedIPs.',
    'validation.peer_allowed_invalid': 'Peer {peer}: neveljaven AllowedIPs: {value}',
    'validation.peer_endpoint_invalid': 'Peer {peer}: endpoint mora imeti obliko host:port ali [IPv6]:port.',
    'validation.peer_keepalive_invalid': 'Peer {peer}: PersistentKeepalive mora biti število od 0 do 65535.',
    'parser.interface_duplicate': 'Konfiguracija lahko vsebuje samo en razdelek [Interface].',
    'parser.interface_before_peer': 'Razdelek [Interface] mora biti pred razdelki [Peer].',
    'parser.peer_before_interface': 'Razdelek [Peer] ne sme biti pred razdelkom [Interface].',
    'parser.unknown_section': 'Neznan razdelek [{section}].',
    'parser.option_outside_section': 'Možnost je zunaj razdelka.',
    'parser.interface_missing': 'Manjka zahtevani razdelek [Interface].',
    'parser.section_header_invalid': 'Neveljavna glava razdelka.',
    'parser.section_name_empty': 'Ime razdelka je prazno.',
    'parser.option_expected': 'Pričakovana je bila možnost v obliki Ključ = Vrednost.',
    'parser.option_name_empty': 'Ime možnosti je prazno.',
    'parser.line_error': 'Vrstica {line}: {message}',
})

STRINGS.update({
    'backend.invalid_tunnel_name': 'Neveljavno ime tunela.',
    'backend.timeout': 'Avtorizacija ali operacija je presegla časovno omejitev.',
    'backend.pkexec_missing': 'Programa pkexec ni bilo mogoče najti.',
    'backend.authorization_cancelled': 'Avtorizacija je bila preklicana.',
    'backend.authorization_failed': 'Avtorizacija ni uspela.',
    'backend.helper_no_response': 'Pomožni program ni vrnil odgovora.',
    'backend.helper_invalid_json': 'Pomožni program je vrnil neveljaven odgovor.',
    'backend.helper_invalid_format': 'Pomožni program je vrnil odgovor v neveljavni obliki.',
    'backend.operation_failed': 'Operacija ni uspela.',
    'backend.invalid_tunnel_list': 'Pomožni program je vrnil neveljaven seznam tunelov.',
    'backend.invalid_snapshot': 'Pomožni program je vrnil neveljaven posnetek.',
    'backend.config_missing': 'Pomožni program ni vrnil vsebine konfiguracije.',
    'backend.private_key_generate_failed': 'Zasebnega ključa WireGuard ni bilo mogoče ustvariti.',
    'backend.genkey_failed': 'Ukaz wg genkey ni uspel.',
    'backend.genkey_empty': 'wg genkey je vrnil prazen ključ.',
    'backend.private_key_empty': 'Zasebni ključ ne sme biti prazen.',
    'backend.public_key_generate_failed': 'Javnega ključa ni bilo mogoče izpeljati.',
    'backend.pubkey_failed': 'Ukaz wg pubkey ni uspel.',
    'backend.pubkey_empty': 'wg pubkey je vrnil prazen ključ.',
    'backend.config_empty': 'Konfiguracija ne sme biti prazna.',
    'backend.config_nul': 'Konfiguracija vsebuje prepovedan znak NUL.',
    'backend.invalid_backup_name': 'Neveljavno ime datoteke varnostne kopije.',
    'client_store.client_exists': 'Odjemalec »{name}« je že shranjen.',
    'provisioning.server_private_key_missing': 'Konfiguracija strežnika ne vsebuje PrivateKey.',
    'serializer.unsupported_line_type': 'Nepodprta vrsta vrstice: {kind}',
    'error.with_detail': '{message}\n\nPodrobnosti: {detail}',
})
