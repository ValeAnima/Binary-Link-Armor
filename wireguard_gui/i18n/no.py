STRINGS = {
    "language.name": "Norsk",

    "app.subtitle": "Sikker tunnelstyring",
    "app.checking": "Kontrollerer…",
    "global.no_active_tunnels": "○ Ingen aktive tunneler",

    "sidebar.tunnels": "TUNNELER",
    "sidebar.add_tunnel": "+ Legg til tunnel",
    "sidebar.refresh": "Oppdater",

    "tunnel.active": "● GRENSESNITT AKTIVT",
    "tunnel.active_description": "WireGuard-grensesnittet er aktivt.",
    "tunnel.disconnected": "○ FRAKOBLET",
    "tunnel.disconnected_description": "Tunnelen er for øyeblikket deaktivert.",
    "tunnel.select": "Velg tunnel",
    "tunnel.select_help": "Velg en tunnel fra listen til venstre.",
    "tunnel.connect": "Koble til",
    "tunnel.disconnect": "Koble fra",
    "tunnel.card_active": "Aktiv",
    "tunnel.card_disconnected": "Frakoblet",
    "tunnel.edit": "Rediger konfigurasjon",
    "tunnel.delete": "Slett tunnel",

    "metric.address_title": "Adresse",
    "metric.handshake_title": "Handshake",
    "metric.rx_title": "Mottatt",
    "metric.tx_title": "Sendt",

    "metric.address": "Grensesnittadresse",
    "metric.handshake": "Siste peeraktivitet",
    "metric.rx": "Mottatte data",
    "metric.tx": "Sendte data",

    "peer.heading": "PEERS",
    "peer.add_device": "+ Legg til enhet",
    "peer.connect_hint": (
        "Koble til tunnelen for å vise peerinformasjon."
    ),
}

STRINGS.update({
    "add_tunnel.title": "Legg til tunnel",
    "add_tunnel.prompt": "Navn på den nye tunnelen:",
    "add_tunnel.ok": "OK",
    "add_tunnel.cancel": "Avbryt",

    "wizard.window_title": "Ny tunnel — {name}",
    "wizard.title": "Konfigurer en ny tunnel",
    "wizard.description": (
        "Skriv inn grunnleggende informasjon. Binary Link Armor forbereder "
        "WireGuard-konfigurasjonen for deg."
    ),

    "wizard.interface.title": "Denne enheten",
    "wizard.interface.help": (
        "Dette er adressen enheten bruker inne i VPN-et. "
        "Du får den vanligvis fra VPN-administratoren eller finner den "
        "i serverkonfigurasjonen."
    ),
    "wizard.address.title": "VPN-adresse for denne enheten",
    "wizard.address.placeholder": "f.eks. 10.10.0.2/24",
    "wizard.address.help": (
        "Dette er ikke adressen til VPN-serveren. Det er den private adressen "
        "som er tildelt enheten inne i tunnelen."
    ),

    "wizard.dns_mode.title": "Hvilken DNS skal brukes?",
    "wizard.dns_mode.system": "Bruk systemets DNS",
    "wizard.dns_mode.custom": "Bruk egen DNS",
    "wizard.dns_mode.system_help": (
        "Det enkleste valget. Systemet beholder de gjeldende DNS-innstillingene."
    ),
    "wizard.dns_mode.custom_help": (
        "Tunnelen bruker DNS-serveren du angir."
    ),
    "wizard.dns.title": "Egen DNS-server",
    "wizard.dns.placeholder": "f.eks. 1.1.1.1",
    "wizard.dns.help": (
        "Skriv inn adressen til DNS-serveren som skal brukes mens tunnelen er aktiv."
    ),

    "wizard.peer.title": "Ekstern side",
    "wizard.peer.help": (
        "Dette er WireGuard-serveren eller en annen enhet du vil opprette forbindelse til."
    ),
    "wizard.public_key.title": "Offentlig nøkkel for server / ekstern enhet",
    "wizard.public_key.placeholder": "lim inn WireGuard-nøkkelen på 44 tegn",
    "wizard.public_key.help": (
        "Du trenger den offentlige nøkkelen til enheten du vil koble til. "
        "Du får den vanligvis fra VPN-administratoren eller finner den "
        "i serverkonfigurasjonen."
    ),
    "wizard.endpoint.title": "Serveradresse",
    "wizard.endpoint.placeholder": "f.eks. vpn.example.com:51820",
    "wizard.endpoint.help": (
        "Skriv inn serverens vertsnavn eller IP-adresse og WireGuard-port."
    ),

    "wizard.routing.title": "Hva skal gå gjennom VPN?",
    "wizard.routing.remote": "Bare det valgte nettverket",
    "wizard.routing.full": "All Internett-trafikk",
    "wizard.routing.custom": "Egendefinerte innstillinger",
    "wizard.routing.remote_help": (
        "Det vanligste valget. Internett fungerer normalt, og bare trafikk til "
        "det valgte nettverket går gjennom VPN."
    ),
    "wizard.routing.full_help": (
        "All IPv4- og IPv6-trafikk sendes gjennom VPN."
    ),
    "wizard.routing.custom_help": "Modus for avanserte brukere.",

    "wizard.allowed.title": "Eksternt nettverk",
    "wizard.allowed.placeholder": "f.eks. 10.10.0.0/24",
    "wizard.allowed.custom_placeholder": "f.eks. 10.10.0.0/24, 172.16.0.0/16",
    "wizard.allowed.help": (
        "Skriv inn nettverket som er tilgjengelig på den andre siden av tunnelen."
    ),
    "wizard.allowed.custom_help": (
        "Skriv inn ett eller flere nettverk, atskilt med komma."
    ),

    "wizard.keepalive.title": "Hold forbindelsen aktiv bak ruter/NAT",
    "wizard.keepalive.help": (
        "Anbefales for bærbare datamaskiner, hjemmenettverk og mobile enheter. "
        "Binary Link Armor bruker verdien 25 sekunder."
    ),

    "wizard.advanced": "Avansert modus",
    "wizard.cancel": "Avbryt",
    "wizard.create": "Opprett tunnel",

    "wizard.validation.public_key": (
        "Den offentlige nøkkelen må være en gyldig WireGuard-nøkkel på 44 tegn."
    ),
    "wizard.validation.endpoint": (
        "Skriv inn en adresse med port, f.eks. vpn.example.com:51820."
    ),
    "wizard.validation.allowed": (
        "Skriv inn en gyldig adresse eller et nettverk, f.eks. 10.10.0.0/24."
    ),
    "wizard.validation.keepalive": "Skriv inn et antall sekunder mellom 0 og 65535.",
    "wizard.validation.public_key_ok": "Den offentlige nøkkelen ser gyldig ut.",
    "wizard.validation.endpoint_ok": "Serveradressen ser gyldig ut.",
    "wizard.validation.address_missing": (
        "Skriv inn VPN-adressen til denne enheten, f.eks. 10.10.0.2/24."
    ),
    "wizard.validation.endpoint_missing": (
        "Skriv inn serveradresse og port, f.eks. vpn.example.com:51820."
    ),
    "wizard.validation.network_missing": (
        "Skriv inn et nettverk som er tilgjengelig via VPN, f.eks. 10.10.0.0/24."
    ),
    "wizard.validation.dns_missing": (
        "Skriv inn adressen til en DNS-server, f.eks. 1.1.1.1."
    ),

    "wizard.status.errors": "Fyll ut eller korriger de markerte feltene.",
    "wizard.status.warnings": (
        "Konfigurasjonen kan opprettes, men kontroller advarslene."
    ),
    "wizard.status.ready": "Konfigurasjonen er klar.",

    "wizard.advanced_title": "Ny tunnel — {name} — avansert modus",
})

STRINGS.update({
    "device.window_title": "Legg til enhet — {tunnel}",
    "device.title": "Legg til enhet",
    "device.description": (
        "Opprett en ny peer for tunnelen «{tunnel}». Binary Link Armor "
        "genererer nøklene og QR-konfigurasjonen."
    ),
    "device.name.title": "Enhetsnavn",
    "device.name.placeholder": "f.eks. client-device",
    "device.name.help": (
        "Binary Link Armor bruker dette navnet til å identifisere enheten."
    ),
    "device.address.title": "Enhetens VPN-adresse",
    "device.address.placeholder": "f.eks. 10.99.0.3/32",
    "device.address.help": (
        "En unik adresse for denne enheten inne i WireGuard-tunnelen."
    ),
    "device.endpoint.title": "Serverendpoint",
    "device.endpoint.placeholder": "f.eks. 192.168.0.150:51820",
    "device.endpoint.help": (
        "Adressen der enheten kan nå denne WireGuard-tunnelen."
    ),
    "device.routing.title": "Hva skal gå gjennom VPN?",
    "device.routing.remote": "Bare nettverket til denne tunnelen",
    "device.routing.full": "All Internett-trafikk",
    "device.routing.custom": "Egendefinerte innstillinger",
    "device.routing.default_help": (
        "Det sikreste valget for tilgang til enheter i VPN-nettverket."
    ),
    "device.routing.remote_help": (
        "Bare trafikk til det angitte nettverket går gjennom VPN."
    ),
    "device.routing.full_help": (
        "All IPv4- og IPv6-trafikk fra enheten blir rutet gjennom VPN."
    ),
    "device.routing.custom_help": (
        "Du kan skrive inn flere nettverk, atskilt med komma."
    ),
    "device.allowed.title": "Nettverk tilgjengelige via VPN",
    "device.allowed.placeholder": "f.eks. 10.99.0.0/24",
    "device.allowed.help": (
        "Skriv inn ett eller flere nettverk, atskilt med komma."
    ),
    "device.dns.title": "DNS",
    "device.dns.system": "Ikke endre DNS",
    "device.dns.custom": "Egen DNS",
    "device.dns_server.title": "DNS-server",
    "device.dns_server.placeholder": "f.eks. 1.1.1.1",
    "device.dns_server.help": (
        "Valgfri DNS som brukes ved tilkobling gjennom denne tunnelen."
    ),
    "device.keepalive.title": "Hold forbindelsen aktiv bak NAT",
    "device.keepalive.help": (
        "Anbefales for iPhone, iPad, bærbare datamaskiner og mobile enheter. Verdi: 25 s."
    ),
    "device.cancel": "Avbryt",
    "device.create": "Opprett enhet",
    "device.validation.name_missing": "Skriv inn et enhetsnavn.",
    "device.validation.address_missing": "Skriv inn enhetens VPN-adresse.",
    "device.validation.address_invalid": "Enhetsadressen er ugyldig.",
    "device.validation.endpoint_missing": "Skriv inn serverendpoint.",
    "device.validation.endpoint_port": "Endpoint må inneholde en port.",
    "device.validation.network_missing": "Skriv inn et nettverk som er tilgjengelig via VPN.",
    "device.validation.dns_missing": "Skriv inn DNS-serverens adresse.",
    "device.status.ready": "Enhetskonfigurasjonen er klar.",

    "global.refreshing": "Oppdaterer…",
    "global.read_error": "Feil ved lesing av WireGuard",
    "global.active_tunnels.one": "{count} aktiv tunnel",
    "global.active_tunnels.other": "{count} aktive tunneler",

    "peer.active_empty": "Tunnelen er aktiv, men returnerte ingen peers.",
    "peer.count.one": "{count} peer",
    "peer.count.other": "{count} peers",
    "peer.no_tunnel_selected": "Ingen tunnel valgt.",
})

STRINGS.update({
    "config_editor.window_title": "Rediger konfigurasjon — {tunnel}",
    "config_editor.title": "Konfigurasjon: {tunnel}",
    "config_editor.description": (
        "Du redigerer WireGuard-konfigurasjonsfilen direkte. "
        "Private nøkler er synlige i dette vinduet."
    ),
    "config_editor.checking": "Kontrollerer konfigurasjonen…",
    "config_editor.validate": "Kontroller",
    "config_editor.cancel": "Avbryt",
    "config_editor.save": "Lagre",

    "config_editor.unsaved": "Ulagrede endringer",
    "config_editor.changed": (
        "Konfigurasjonen er endret — kjør kontrollen."
    ),
    "config_editor.more": " (+{count} flere)",

    "config_editor.valid_warning": (
        "Konfigurasjonen er gyldig. Advarsel: {message}{suffix}"
    ),
    "config_editor.valid": "Konfigurasjonen er gyldig.",

    "config_editor.invalid_title": "Ugyldig konfigurasjon",
    "config_editor.invalid_body": (
        "Konfigurasjonen inneholder feil. "
        "Rett dem før du lagrer."
    ),

    "config_editor.discard_title": "Ulagrede endringer",
    "config_editor.discard_body": (
        "Konfigurasjonen inneholder ulagrede endringer.\n\n"
        "Er du sikker på at du vil forkaste dem?"
    ),
    "config_editor.discard": "Forkast",
    "config_editor.keep_editing": "Avbryt",
})

STRINGS.update({
    "qr.window_title": "WireGuard-konfigurasjon",
    "qr.heading": "Skann koden i WireGuard-appen",
    "qr.help": (
        "Åpne WireGuard på iPad eller iPhone, velg "
        "«Add a Tunnel» → «Create from QR Code», og skann koden."
    ),
    "qr.warning": (
        "Denne koden inneholder den private nøkkelen for konfigurasjonen. "
        "Behandle den som et passord."
    ),
    "qr.done": "Ferdig",
})

STRINGS.update({
    "peer_card.show_qr": "Vis QR",
    "peer_card.export": 'Eksporter konfigurasjon',
    "peer_card.edit_peer": 'Edit peer',
    "peer_card.copy_public_key": 'Copy PublicKey',
    "peer_card.edit_peer_description": 'Edit the WireGuard parameters for this peer.',
    "peer_card.peer_not_found": "Peer was not found in the tunnel configuration.",
    "peer_card.revoke": 'Tilbakekall tilgang',
    "peer_card.revoke_confirm": 'Tilbakekalle tilgangen for «{name}»?',
    "peer_card.rename": 'Gi nytt navn',
    "peer_card.rename_prompt": 'Nytt enhetsnavn:',
    "peer_card.endpoint": "ENDEPUNKT",
    "peer_card.allowed_ips": "TILLATTE IP-ADRESSER",
    "peer_card.public_key": "OFFENTLIG NØKKEL",
    "peer_card.handshake": "HANDSHAKE",

    "peer_card.no_handshake": "Ingen handshake",
    "peer_card.connected": "TILKOBLET",
    "peer_card.inactive": "INAKTIV",
    "peer_card.revoked": 'TILGANG TILBAKEKALT',
    "peer_card.status_no_handshake": "INGEN HANDSHAKE",
    "peer_card.tunnel_disconnected": 'TUNNEL FRAKOBLET',

    "peer_card.seconds_ago": "for {count} s siden",
    "peer_card.minutes_ago": "for {count} min siden",
    "peer_card.hours_ago": "for {count} t siden",
    "peer_card.days_ago": "for {count} d siden",

    "peer_card.rx": "RX",
    "peer_card.tx": "TX",
})

STRINGS.update({
    "editor.no_changes_title": "Ingen endringer",
    "editor.no_changes_body": "Konfigurasjonen er ikke endret.",

    "editor.active_title": "Aktiv tunnel",
    "editor.active_text": "Tunnelen «{tunnel}» er aktiv.",
    "editor.active_info": (
        "Tunnelen må startes på nytt før endringene i konfigurasjonen "
        "trer i kraft."
    ),
    "editor.save_only": "Lagre uten omstart",
    "editor.save_restart": "Lagre og start på nytt",
    "editor.cancel": "Avbryt",

    "editor.restart_success_title": "Tunnelen er startet på nytt",
    "editor.restart_success_body": (
        "Konfigurasjonen er lagret og tunnelen er startet på nytt."
    ),
    "editor.previous_backup": (
        "\n\nSikkerhetskopi av forrige konfigurasjon:\n{path}"
    ),

    "editor.restart_failed_title": "Omstart av tunnelen mislyktes",
    "editor.restart_failed_body": (
        "Konfigurasjonen ble lagret, men tunnelen kunne ikke startes på nytt."
    ),
    "editor.restore_previous": "Gjenopprett forrige konfigurasjon",
    "editor.close": "Lukk",

    "editor.restore_failed_title": "Konfigurasjonen kunne ikke gjenopprettes",

    "editor.restored_title": "Konfigurasjon gjenopprettet",
    "editor.restored_body": "Forrige konfigurasjon er gjenopprettet.",
    "editor.recovery_backup": (
        "\n\nKonfigurasjonen som nettopp ble rullet tilbake, ble også "
        "sikkerhetskopiert:\n{path}"
    ),
    "editor.retry_restart": (
        "\n\nVil du prøve å starte tunnelen på nytt igjen?"
    ),

    "editor.still_down_title": "Tunnelen er fortsatt utilgjengelig",
    "editor.still_down_body": (
        "Forrige konfigurasjon ble gjenopprettet, men tunnelen kunne "
        "fortsatt ikke startes på nytt.\n\n{error}"
    ),
    "editor.restored_restarted_body": (
        "Forrige konfigurasjon ble gjenopprettet og tunnelen startet på nytt."
    ),

    "editor.saved_title": "Konfigurasjon lagret",
    "editor.saved_body": "Konfigurasjonen er lagret.",
    "editor.backup_created": "\n\nSikkerhetskopi opprettet:\n{path}",
    "editor.restart_pending": (
        "\n\nTunnelen bruker fortsatt den forrige konfigurasjonen. "
        "Endringene trer i kraft etter en omstart."
    ),
})

STRINGS.update({
    "tunnel.disconnected_status": "○ FRAKOBLET",
    "metric.handshake_title": "Handshake",
    "metric.handshake_description": "Siste peer-aktivitet",
    "peer.section_title": "PEERS",
    "peer.connect_button": "Koble til",
    "peer.zero": "0 peers",

    "context.undo": "Angre",
    "context.redo": "Gjør om",
    "context.cut": "Klipp ut",
    "context.copy": "Kopier",
    "context.paste": "Lim inn",
    "context.delete": "Slett",
    "context.select_all": "Merk alt",
})

STRINGS.update({
    "actions.name_empty": "Tunnelnavnet kan ikke være tomt.",
    "actions.name_invalid": (
        "Ugyldig tunnelnavn.\n\n"
        "Bare bokstaver, tall og følgende tegn er tillatt: _ . -\n"
        "Maksimal lengde: 15 tegn."
    ),
    "actions.name_exists": "Tunnelen «{name}» finnes allerede.",

    "actions.created_title": "Tunnel opprettet",
    "actions.created_body": "Tunnelen «{name}» er opprettet.",

    "actions.device_add_failed_title": "Enheten kunne ikke legges til",

    "actions.delete_title": "Slett tunnel",
    "actions.delete_active_body": (
        "En aktiv tunnel kan ikke slettes.\n\n"
        "Koble den fra først."
    ),
    "actions.delete_confirm_body": (
        "Er du sikker på at du vil slette tunnelen «{tunnel}»?\n\n"
        "Konfigurasjonsfilen fjernes fra /etc/wireguard."
    ),

    "actions.deleted_title": "Tunnel slettet",
    "actions.deleted_body": "Tunnelen «{tunnel}» er slettet.",
})

STRINGS.update({
    'validation.tunnel_name': 'Tunnelnavnet kan bare inneholde bokstaver, tall, punktum, understrek og bindestrek og må være mellom 1 og 15 tegn langt.',
    'validation.interface_private_key_missing': 'Grensesnittets private nøkkel mangler.',
    'validation.interface_private_key_invalid': 'Den private nøkkelen er ikke en gyldig 32-byte WireGuard Base64-nøkkel.',
    'validation.interface_address_missing': 'Grensesnittet har ingen IP-adresse konfigurert.',
    'validation.interface_address_invalid': 'Ugyldig grensesnittadresse: {address}',
    'validation.interface_dns_invalid': 'Ugyldig DNS-server: {dns}',
    'validation.interface_listen_port': 'ListenPort må være et tall mellom 1 og 65535.',
    'validation.interface_mtu': 'MTU må være et tall mellom 576 og 65535.',
    'validation.peer_public_key_missing': 'Peer {peer}: offentlig nøkkel mangler.',
    'validation.peer_public_key_invalid': 'Peer {peer}: den offentlige nøkkelen har ugyldig format.',
    'validation.peer_preshared_key_invalid': 'Peer {peer}: PresharedKey har ugyldig format.',
    'validation.peer_allowed_missing': 'Peer {peer}: AllowedIPs mangler.',
    'validation.peer_allowed_invalid': 'Peer {peer}: ugyldig AllowedIPs: {value}',
    'validation.peer_endpoint_invalid': 'Peer {peer}: endpoint må ha formatet host:port eller [IPv6]:port.',
    'validation.peer_keepalive_invalid': 'Peer {peer}: PersistentKeepalive må være et tall mellom 0 og 65535.',
    'parser.interface_duplicate': 'Konfigurasjonen kan bare inneholde én [Interface]-seksjon.',
    'parser.interface_before_peer': '[Interface]-seksjonen må komme før [Peer]-seksjonene.',
    'parser.peer_before_interface': 'En [Peer]-seksjon kan ikke komme før [Interface]-seksjonen.',
    'parser.unknown_section': 'Ukjent seksjon [{section}].',
    'parser.option_outside_section': 'Alternativet befinner seg utenfor en seksjon.',
    'parser.interface_missing': 'Den nødvendige [Interface]-seksjonen mangler.',
    'parser.section_header_invalid': 'Ugyldig seksjonsoverskrift.',
    'parser.section_name_empty': 'Seksjonsnavnet er tomt.',
    'parser.option_expected': 'Det ble forventet et alternativ i formatet Nøkkel = Verdi.',
    'parser.option_name_empty': 'Alternativnavnet er tomt.',
    'parser.line_error': 'Linje {line}: {message}',
})

STRINGS.update({
    'backend.invalid_tunnel_name': 'Ugyldig tunnelnavn.',
    'backend.timeout': 'Autorisasjonen eller operasjonen overskred tidsgrensen.',
    'backend.pkexec_missing': 'Programmet pkexec ble ikke funnet.',
    'backend.authorization_cancelled': 'Autorisasjonen ble avbrutt.',
    'backend.authorization_failed': 'Autorisasjonen mislyktes.',
    'backend.helper_no_response': 'Hjelpeprogrammet returnerte ikke noe svar.',
    'backend.helper_invalid_json': 'Hjelpeprogrammet returnerte et ugyldig svar.',
    'backend.helper_invalid_format': 'Hjelpeprogrammet returnerte et svar i ugyldig format.',
    'backend.operation_failed': 'Operasjonen mislyktes.',
    'backend.invalid_tunnel_list': 'Hjelpeprogrammet returnerte en ugyldig tunnelliste.',
    'backend.invalid_snapshot': 'Hjelpeprogrammet returnerte et ugyldig snapshot.',
    'backend.config_missing': 'Hjelpeprogrammet returnerte ikke konfigurasjonsinnhold.',
    'backend.private_key_generate_failed': 'Kunne ikke generere den private WireGuard-nøkkelen.',
    'backend.genkey_failed': 'Kommandoen wg genkey mislyktes.',
    'backend.genkey_empty': 'wg genkey returnerte en tom nøkkel.',
    'backend.private_key_empty': 'Den private nøkkelen kan ikke være tom.',
    'backend.public_key_generate_failed': 'Kunne ikke utlede den offentlige nøkkelen.',
    'backend.pubkey_failed': 'Kommandoen wg pubkey mislyktes.',
    'backend.pubkey_empty': 'wg pubkey returnerte en tom nøkkel.',
    'backend.config_empty': 'Konfigurasjonen kan ikke være tom.',
    'backend.config_nul': 'Konfigurasjonen inneholder et forbudt NUL-tegn.',
    'backend.invalid_backup_name': 'Ugyldig navn på sikkerhetskopifil.',
    'client_store.client_exists': 'Klienten «{name}» er allerede lagret.',
    'provisioning.server_private_key_missing': 'Serverkonfigurasjonen inneholder ikke PrivateKey.',
    'serializer.unsupported_line_type': 'Linjetypen støttes ikke: {kind}',
    'error.with_detail': '{message}\n\nDetaljer: {detail}',
})
