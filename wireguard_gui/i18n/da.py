STRINGS = {
    "language.name": "Dansk",

    "app.subtitle": "Sikker tunnelstyring",
    "app.checking": "Kontrollerer…",
    "global.no_active_tunnels": "○ Ingen aktive tunneler",

    "sidebar.tunnels": "TUNNELER",
    "sidebar.add_tunnel": "+ Tilføj tunnel",
    "sidebar.refresh": "Opdater",

    "tunnel.active": "● GRÆNSEFLADE AKTIV",
    "tunnel.active_description": "WireGuard-grænsefladen er aktiv.",
    "tunnel.disconnected": "○ AFBRUDT",
    "tunnel.disconnected_description": "Tunnelen er i øjeblikket deaktiveret.",
    "tunnel.select": "Vælg tunnel",
    "tunnel.select_help": "Vælg en tunnel fra listen til venstre.",
    "tunnel.connect": "Forbind",
    "tunnel.disconnect": "Afbryd",
    "tunnel.card_active": "Aktiv",
    "tunnel.card_disconnected": "Afbrudt",
    "tunnel.edit": "Rediger konfiguration",
    "tunnel.delete": "Slet tunnel",

    "metric.address_title": "Adresse",
    "metric.handshake_title": "Handshake",
    "metric.rx_title": "Modtaget",
    "metric.tx_title": "Sendt",

    "metric.address": "Grænsefladeadresse",
    "metric.handshake": "Seneste peeraktivitet",
    "metric.rx": "Modtagne data",
    "metric.tx": "Sendte data",

    "peer.heading": "PEERS",
    "peer.add_device": "+ Tilføj enhed",
    "peer.connect_hint": (
        "Forbind tunnelen for at vise peerinformation."
    ),
}

STRINGS.update({
    "add_tunnel.title": "Tilføj tunnel",
    "add_tunnel.prompt": "Navn på den nye tunnel:",
    "add_tunnel.ok": "OK",
    "add_tunnel.cancel": "Annuller",

    "wizard.window_title": "Ny tunnel — {name}",
    "wizard.title": "Konfigurer en ny tunnel",
    "wizard.description": (
        "Indtast de grundlæggende oplysninger. Binary Link Armor forbereder "
        "WireGuard-konfigurationen for dig."
    ),

    "wizard.interface.title": "Denne enhed",
    "wizard.interface.help": (
        "Dette er den adresse, enheden bruger i VPN'et. "
        "Den leveres normalt af VPN-administratoren eller findes i serverkonfigurationen."
    ),
    "wizard.address.title": "VPN-adresse for denne enhed",
    "wizard.address.placeholder": "f.eks. 10.10.0.2/24",
    "wizard.address.help": (
        "Dette er ikke VPN-serverens adresse. Det er den private adresse, "
        "som er tildelt enheden inde i tunnelen."
    ),

    "wizard.dns_mode.title": "Hvilken DNS skal bruges?",
    "wizard.dns_mode.system": "Brug systemets DNS",
    "wizard.dns_mode.custom": "Brug egen DNS",
    "wizard.dns_mode.system_help": (
        "Den enkleste mulighed. Systemet beholder sine nuværende DNS-indstillinger."
    ),
    "wizard.dns_mode.custom_help": (
        "Tunnelen bruger den DNS-server, du angiver."
    ),
    "wizard.dns.title": "Egen DNS-server",
    "wizard.dns.placeholder": "f.eks. 1.1.1.1",
    "wizard.dns.help": (
        "Indtast adressen på den DNS-server, der skal bruges, mens tunnelen er aktiv."
    ),

    "wizard.peer.title": "Fjernside",
    "wizard.peer.help": (
        "Dette er WireGuard-serveren eller en anden enhed, som du vil oprette forbindelse til."
    ),
    "wizard.public_key.title": "Offentlig nøgle for server / fjernenhed",
    "wizard.public_key.placeholder": "indsæt WireGuard-nøglen på 44 tegn",
    "wizard.public_key.help": (
        "Du skal bruge den offentlige nøgle for den enhed, du vil forbinde til. "
        "Den fås normalt fra VPN-administratoren eller fra serverkonfigurationen."
    ),
    "wizard.endpoint.title": "Serveradresse",
    "wizard.endpoint.placeholder": "f.eks. vpn.example.com:51820",
    "wizard.endpoint.help": (
        "Indtast serverens værtsnavn eller IP-adresse og WireGuard-port."
    ),

    "wizard.routing.title": "Hvad skal gå gennem VPN?",
    "wizard.routing.remote": "Kun det valgte netværk",
    "wizard.routing.full": "Al internettrafik",
    "wizard.routing.custom": "Brugerdefinerede indstillinger",
    "wizard.routing.remote_help": (
        "Den mest almindelige mulighed. Internet fungerer normalt, og kun trafik til "
        "det valgte netværk går gennem VPN."
    ),
    "wizard.routing.full_help": (
        "Al IPv4- og IPv6-trafik sendes gennem VPN."
    ),
    "wizard.routing.custom_help": "Tilstand for avancerede brugere.",

    "wizard.allowed.title": "Fjernnetværk",
    "wizard.allowed.placeholder": "f.eks. 10.10.0.0/24",
    "wizard.allowed.custom_placeholder": "f.eks. 10.10.0.0/24, 172.16.0.0/16",
    "wizard.allowed.help": (
        "Indtast det netværk, der er tilgængeligt på den anden side af tunnelen."
    ),
    "wizard.allowed.custom_help": (
        "Indtast et eller flere netværk adskilt med kommaer."
    ),

    "wizard.keepalive.title": "Hold forbindelsen aktiv bag router/NAT",
    "wizard.keepalive.help": (
        "Anbefales til bærbare computere, hjemmenetværk og mobile enheder. "
        "Binary Link Armor bruger værdien 25 sekunder."
    ),

    "wizard.advanced": "Avanceret tilstand",
    "wizard.cancel": "Annuller",
    "wizard.create": "Opret tunnel",

    "wizard.validation.public_key": (
        "Den offentlige nøgle skal være en gyldig WireGuard-nøgle på 44 tegn."
    ),
    "wizard.validation.endpoint": (
        "Indtast en adresse med port, f.eks. vpn.example.com:51820."
    ),
    "wizard.validation.allowed": (
        "Indtast en gyldig adresse eller et netværk, f.eks. 10.10.0.0/24."
    ),
    "wizard.validation.keepalive": "Indtast et antal sekunder mellem 0 og 65535.",
    "wizard.validation.public_key_ok": "Den offentlige nøgle ser gyldig ud.",
    "wizard.validation.endpoint_ok": "Serveradressen ser gyldig ud.",
    "wizard.validation.address_missing": (
        "Indtast VPN-adressen for denne enhed, f.eks. 10.10.0.2/24."
    ),
    "wizard.validation.endpoint_missing": (
        "Indtast serveradresse og port, f.eks. vpn.example.com:51820."
    ),
    "wizard.validation.network_missing": (
        "Indtast et netværk, der er tilgængeligt via VPN, f.eks. 10.10.0.0/24."
    ),
    "wizard.validation.dns_missing": (
        "Indtast adressen på en DNS-server, f.eks. 1.1.1.1."
    ),

    "wizard.status.errors": "Udfyld eller ret de markerede felter.",
    "wizard.status.warnings": (
        "Konfigurationen kan oprettes, men kontroller advarslerne."
    ),
    "wizard.status.ready": "Konfigurationen er klar.",

    "wizard.advanced_title": "Ny tunnel — {name} — avanceret tilstand",
})

STRINGS.update({
    "device.window_title": "Tilføj enhed — {tunnel}",
    "device.title": "Tilføj enhed",
    "device.description": (
        "Opret en ny peer til tunnelen “{tunnel}”. Binary Link Armor "
        "genererer nøglerne og QR-konfigurationen."
    ),
    "device.name.title": "Enhedsnavn",
    "device.name.placeholder": "f.eks. client-device",
    "device.name.help": (
        "Binary Link Armor bruger dette navn til at identificere enheden."
    ),
    "device.address.title": "Enhedens VPN-adresse",
    "device.address.placeholder": "f.eks. 10.99.0.3/32",
    "device.address.help": (
        "En unik adresse til denne enhed i WireGuard-tunnelen."
    ),
    "device.endpoint.title": "Serverendpoint",
    "device.endpoint.placeholder": "f.eks. 192.168.0.150:51820",
    "device.endpoint.help": (
        "Adressen hvor enheden kan nå denne WireGuard-tunnel."
    ),
    "device.routing.title": "Hvad skal gå gennem VPN?",
    "device.routing.remote": "Kun denne tunnels netværk",
    "device.routing.full": "Al internettrafik",
    "device.routing.custom": "Brugerdefinerede indstillinger",
    "device.routing.default_help": (
        "Det sikreste valg til adgang til enheder på VPN-netværket."
    ),
    "device.routing.remote_help": (
        "Kun trafik til det angivne netværk går gennem VPN."
    ),
    "device.routing.full_help": (
        "Al IPv4- og IPv6-trafik fra enheden dirigeres gennem VPN."
    ),
    "device.routing.custom_help": (
        "Du kan indtaste flere netværk adskilt med kommaer."
    ),
    "device.allowed.title": "Netværk tilgængelige via VPN",
    "device.allowed.placeholder": "f.eks. 10.99.0.0/24",
    "device.allowed.help": (
        "Indtast et eller flere netværk adskilt med kommaer."
    ),
    "device.dns.title": "DNS",
    "device.dns.system": "Skift ikke DNS",
    "device.dns.custom": "Egen DNS",
    "device.dns_server.title": "DNS-server",
    "device.dns_server.placeholder": "f.eks. 1.1.1.1",
    "device.dns_server.help": (
        "Valgfri DNS, der bruges ved forbindelse gennem denne tunnel."
    ),
    "device.keepalive.title": "Hold forbindelsen aktiv bag NAT",
    "device.keepalive.help": (
        "Anbefales til iPhone, iPad, bærbare computere og mobile enheder. Værdi: 25 s."
    ),
    "device.cancel": "Annuller",
    "device.create": "Opret enhed",
    "device.validation.name_missing": "Indtast et enhedsnavn.",
    "device.validation.address_missing": "Indtast enhedens VPN-adresse.",
    "device.validation.address_invalid": "Enhedsadressen er ugyldig.",
    "device.validation.endpoint_missing": "Indtast serverendpoint.",
    "device.validation.endpoint_port": "Endpoint skal indeholde en port.",
    "device.validation.network_missing": "Indtast et netværk, der er tilgængeligt via VPN.",
    "device.validation.dns_missing": "Indtast DNS-serverens adresse.",
    "device.status.ready": "Enhedskonfigurationen er klar.",

    "global.refreshing": "Opdaterer…",
    "global.read_error": "Fejl ved læsning af WireGuard",
    "global.active_tunnels.one": "{count} aktiv tunnel",
    "global.active_tunnels.other": "{count} aktive tunneler",

    "peer.active_empty": "Tunnelen er aktiv, men returnerede ingen peers.",
    "peer.count.one": "{count} peer",
    "peer.count.other": "{count} peers",
    "peer.no_tunnel_selected": "Ingen tunnel valgt.",
})

STRINGS.update({
    "config_editor.window_title": "Rediger konfiguration — {tunnel}",
    "config_editor.title": "Konfiguration: {tunnel}",
    "config_editor.description": (
        "Du redigerer WireGuard-konfigurationsfilen direkte. "
        "Private nøgler er synlige i dette vindue."
    ),
    "config_editor.checking": "Kontrollerer konfigurationen…",
    "config_editor.validate": "Kontrollér",
    "config_editor.cancel": "Annuller",
    "config_editor.save": "Gem",

    "config_editor.unsaved": "Ikke-gemte ændringer",
    "config_editor.changed": (
        "Konfigurationen er ændret — kør kontrollen."
    ),
    "config_editor.more": " (+{count} flere)",

    "config_editor.valid_warning": (
        "Konfigurationen er gyldig. Advarsel: {message}{suffix}"
    ),
    "config_editor.valid": "Konfigurationen er gyldig.",

    "config_editor.invalid_title": "Ugyldig konfiguration",
    "config_editor.invalid_body": (
        "Konfigurationen indeholder fejl. "
        "Ret dem før du gemmer."
    ),

    "config_editor.discard_title": "Ikke-gemte ændringer",
    "config_editor.discard_body": (
        "Konfigurationen indeholder ikke-gemte ændringer.\n\n"
        "Er du sikker på, at du vil kassere dem?"
    ),
    "config_editor.discard": "Kassér",
    "config_editor.keep_editing": "Annuller",
})

STRINGS.update({
    "qr.window_title": "WireGuard-konfiguration",
    "qr.heading": "Scan koden i WireGuard-appen",
    "qr.help": (
        "Åbn WireGuard på din iPad eller iPhone, vælg "
        "„Add a Tunnel“ → „Create from QR Code“, og scan koden."
    ),
    "qr.warning": (
        "Denne kode indeholder konfigurationens private nøgle. "
        "Behandl den som en adgangskode."
    ),
    "qr.done": "Færdig",
})

STRINGS.update({
    "peer_card.show_qr": "Vis QR",
    "peer_card.export": 'Eksporter konfiguration',
    "peer_card.edit_peer": 'Edit peer',
    "peer_card.copy_public_key": 'Copy PublicKey',
    "peer_card.edit_peer_description": 'Edit the WireGuard parameters for this peer.',
    "peer_card.peer_not_found": "Peer was not found in the tunnel configuration.",
    "peer_card.revoke": 'Tilbagekald adgang',
    "peer_card.revoke_confirm": 'Vil du tilbagekalde adgangen for „{name}“?',
    "peer_card.rename": 'Omdøb',
    "peer_card.rename_prompt": 'Nyt enhedsnavn:',
    "peer_card.endpoint": "SLUTPUNKT",
    "peer_card.allowed_ips": "TILLADTE IP-ADRESSER",
    "peer_card.public_key": "OFFENTLIG NØGLE",
    "peer_card.handshake": "HANDSHAKE",

    "peer_card.no_handshake": "Ingen handshake",
    "peer_card.connected": "FORBUNDET",
    "peer_card.inactive": "INAKTIV",
    "peer_card.revoked": 'ADGANG TILBAGEKALDT',
    "peer_card.status_no_handshake": "INGEN HANDSHAKE",
    "peer_card.tunnel_disconnected": 'TUNNEL AFBRUDT',

    "peer_card.seconds_ago": "for {count} s siden",
    "peer_card.minutes_ago": "for {count} min siden",
    "peer_card.hours_ago": "for {count} t siden",
    "peer_card.days_ago": "for {count} d siden",

    "peer_card.rx": "RX",
    "peer_card.tx": "TX",
})

STRINGS.update({
    "editor.no_changes_title": "Ingen ændringer",
    "editor.no_changes_body": "Konfigurationen er ikke ændret.",

    "editor.active_title": "Aktiv tunnel",
    "editor.active_text": "Tunnelen „{tunnel}“ er aktiv.",
    "editor.active_info": (
        "Tunnelen skal genstartes, før ændringerne i konfigurationen "
        "træder i kraft."
    ),
    "editor.save_only": "Gem uden genstart",
    "editor.save_restart": "Gem og genstart",
    "editor.cancel": "Annuller",

    "editor.restart_success_title": "Tunnelen er genstartet",
    "editor.restart_success_body": (
        "Konfigurationen er gemt, og tunnelen er genstartet."
    ),
    "editor.previous_backup": (
        "\n\nSikkerhedskopi af den tidligere konfiguration:\n{path}"
    ),

    "editor.restart_failed_title": "Genstart af tunnelen mislykkedes",
    "editor.restart_failed_body": (
        "Konfigurationen blev gemt, men tunnelen kunne ikke genstartes."
    ),
    "editor.restore_previous": "Gendan tidligere konfiguration",
    "editor.close": "Luk",

    "editor.restore_failed_title": "Konfigurationen kunne ikke gendannes",

    "editor.restored_title": "Konfiguration gendannet",
    "editor.restored_body": "Den tidligere konfiguration er gendannet.",
    "editor.recovery_backup": (
        "\n\nKonfigurationen, der netop blev rullet tilbage, blev også "
        "sikkerhedskopieret:\n{path}"
    ),
    "editor.retry_restart": (
        "\n\nVil du prøve at genstarte tunnelen igen?"
    ),

    "editor.still_down_title": "Tunnelen er stadig ikke tilgængelig",
    "editor.still_down_body": (
        "Den tidligere konfiguration blev gendannet, men genstart af "
        "tunnelen mislykkedes stadig.\n\n{error}"
    ),
    "editor.restored_restarted_body": (
        "Den tidligere konfiguration blev gendannet, og tunnelen blev genstartet."
    ),

    "editor.saved_title": "Konfiguration gemt",
    "editor.saved_body": "Konfigurationen er gemt.",
    "editor.backup_created": "\n\nSikkerhedskopi oprettet:\n{path}",
    "editor.restart_pending": (
        "\n\nTunnelen bruger stadig den tidligere konfiguration. "
        "Ændringerne træder i kraft efter en genstart."
    ),
})

STRINGS.update({
    "tunnel.disconnected_status": "○ AFBRUDT",
    "metric.handshake_title": "Handshake",
    "metric.handshake_description": "Seneste peer-aktivitet",
    "peer.section_title": "PEERS",
    "peer.connect_button": "Forbind",
    "peer.zero": "0 peers",

    "context.undo": "Fortryd",
    "context.redo": "Gentag",
    "context.cut": "Klip",
    "context.copy": "Kopiér",
    "context.paste": "Indsæt",
    "context.delete": "Slet",
    "context.select_all": "Vælg alt",
})

STRINGS.update({
    "actions.name_empty": "Tunnelnavnet må ikke være tomt.",
    "actions.name_invalid": (
        "Ugyldigt tunnelnavn.\n\n"
        "Kun bogstaver, tal og følgende tegn er tilladt: _ . -\n"
        "Maksimal længde: 15 tegn."
    ),
    "actions.name_exists": "Tunnelen „{name}“ findes allerede.",

    "actions.created_title": "Tunnel oprettet",
    "actions.created_body": "Tunnelen „{name}“ er oprettet.",

    "actions.device_add_failed_title": "Enheden kunne ikke tilføjes",

    "actions.delete_title": "Slet tunnel",
    "actions.delete_active_body": (
        "En aktiv tunnel kan ikke slettes.\n\n"
        "Afbryd den først."
    ),
    "actions.delete_confirm_body": (
        "Er du sikker på, at du vil slette tunnelen „{tunnel}“?\n\n"
        "Konfigurationsfilen fjernes fra /etc/wireguard."
    ),

    "actions.deleted_title": "Tunnel slettet",
    "actions.deleted_body": "Tunnelen „{tunnel}“ er slettet.",
})

STRINGS.update({
    'validation.tunnel_name': 'Tunnelnavnet må kun indeholde bogstaver, tal, punktummer, understregninger og bindestreger og skal være mellem 1 og 15 tegn langt.',
    'validation.interface_private_key_missing': 'Grænsefladens private nøgle mangler.',
    'validation.interface_private_key_invalid': 'Den private nøgle er ikke en gyldig 32-byte WireGuard Base64-nøgle.',
    'validation.interface_address_missing': 'Grænsefladen har ingen IP-adresse konfigureret.',
    'validation.interface_address_invalid': 'Ugyldig grænsefladeadresse: {address}',
    'validation.interface_dns_invalid': 'Ugyldig DNS-server: {dns}',
    'validation.interface_listen_port': 'ListenPort skal være et tal mellem 1 og 65535.',
    'validation.interface_mtu': 'MTU skal være et tal mellem 576 og 65535.',
    'validation.peer_public_key_missing': 'Peer {peer}: offentlig nøgle mangler.',
    'validation.peer_public_key_invalid': 'Peer {peer}: den offentlige nøgle har et ugyldigt format.',
    'validation.peer_preshared_key_invalid': 'Peer {peer}: PresharedKey har et ugyldigt format.',
    'validation.peer_allowed_missing': 'Peer {peer}: AllowedIPs mangler.',
    'validation.peer_allowed_invalid': 'Peer {peer}: ugyldig AllowedIPs: {value}',
    'validation.peer_endpoint_invalid': 'Peer {peer}: endpoint skal have formatet host:port eller [IPv6]:port.',
    'validation.peer_keepalive_invalid': 'Peer {peer}: PersistentKeepalive skal være et tal mellem 0 og 65535.',
    'parser.interface_duplicate': 'Konfigurationen må kun indeholde én [Interface]-sektion.',
    'parser.interface_before_peer': '[Interface]-sektionen skal stå før [Peer]-sektionerne.',
    'parser.peer_before_interface': 'En [Peer]-sektion må ikke stå før [Interface]-sektionen.',
    'parser.unknown_section': 'Ukendt sektion [{section}].',
    'parser.option_outside_section': 'Indstillingen befinder sig uden for en sektion.',
    'parser.interface_missing': 'Den påkrævede [Interface]-sektion mangler.',
    'parser.section_header_invalid': 'Ugyldig sektionsoverskrift.',
    'parser.section_name_empty': 'Sektionsnavnet er tomt.',
    'parser.option_expected': 'Der forventedes en indstilling i formatet Nøgle = Værdi.',
    'parser.option_name_empty': 'Indstillingens navn er tomt.',
    'parser.line_error': 'Linje {line}: {message}',
})

STRINGS.update({
    'backend.invalid_tunnel_name': 'Ugyldigt tunnelnavn.',
    'backend.timeout': 'Godkendelsen eller handlingen overskred tidsgrænsen.',
    'backend.pkexec_missing': 'Programmet pkexec blev ikke fundet.',
    'backend.authorization_cancelled': 'Godkendelsen blev annulleret.',
    'backend.authorization_failed': 'Godkendelsen mislykkedes.',
    'backend.helper_no_response': 'Hjælpeprogrammet returnerede intet svar.',
    'backend.helper_invalid_json': 'Hjælpeprogrammet returnerede et ugyldigt svar.',
    'backend.helper_invalid_format': 'Hjælpeprogrammet returnerede et svar i et ugyldigt format.',
    'backend.operation_failed': 'Handlingen mislykkedes.',
    'backend.invalid_tunnel_list': 'Hjælpeprogrammet returnerede en ugyldig tunnelliste.',
    'backend.invalid_snapshot': 'Hjælpeprogrammet returnerede et ugyldigt snapshot.',
    'backend.config_missing': 'Hjælpeprogrammet returnerede ikke konfigurationsindhold.',
    'backend.private_key_generate_failed': 'WireGuard-privatnøglen kunne ikke genereres.',
    'backend.genkey_failed': 'Kommandoen wg genkey mislykkedes.',
    'backend.genkey_empty': 'wg genkey returnerede en tom nøgle.',
    'backend.private_key_empty': 'Den private nøgle må ikke være tom.',
    'backend.public_key_generate_failed': 'Den offentlige nøgle kunne ikke udledes.',
    'backend.pubkey_failed': 'Kommandoen wg pubkey mislykkedes.',
    'backend.pubkey_empty': 'wg pubkey returnerede en tom nøgle.',
    'backend.config_empty': 'Konfigurationen må ikke være tom.',
    'backend.config_nul': 'Konfigurationen indeholder et forbudt NUL-tegn.',
    'backend.invalid_backup_name': 'Ugyldigt navn på sikkerhedskopifil.',
    'client_store.client_exists': 'Klienten “{name}” er allerede gemt.',
    'provisioning.server_private_key_missing': 'Serverkonfigurationen indeholder ikke PrivateKey.',
    'serializer.unsupported_line_type': 'Ikke-understøttet linjetype: {kind}',
    'error.with_detail': '{message}\n\nDetaljer: {detail}',
})
