STRINGS = {
    "language.name": "Svenska",

    "app.subtitle": "Säker tunnelkontroll",
    "app.checking": "Kontrollerar…",
    "global.no_active_tunnels": "○ Inga aktiva tunnlar",

    "sidebar.tunnels": "TUNNLAR",
    "sidebar.add_tunnel": "+ Lägg till tunnel",
    "sidebar.refresh": "Uppdatera",

    "tunnel.active": "● GRÄNSSNITT AKTIVT",
    "tunnel.active_description": "WireGuard-gränssnittet är aktivt.",
    "tunnel.disconnected": "○ FRÅNKOPPLAD",
    "tunnel.disconnected_description": "Tunneln är för närvarande avstängd.",
    "tunnel.select": "Välj tunnel",
    "tunnel.select_help": "Välj en tunnel från listan till vänster.",
    "tunnel.connect": "Anslut",
    "tunnel.disconnect": "Koppla från",
    "tunnel.card_active": "Aktiv",
    "tunnel.card_disconnected": "Frånkopplad",
    "tunnel.edit": "Redigera konfiguration",
    "tunnel.delete": "Ta bort tunnel",

    "metric.address_title": "Adress",
    "metric.handshake_title": "Handshake",
    "metric.rx_title": "Mottaget",
    "metric.tx_title": "Skickat",

    "metric.address": "Gränssnittsadress",
    "metric.handshake": "Senaste peeraktivitet",
    "metric.rx": "Mottagna data",
    "metric.tx": "Skickade data",

    "peer.heading": "PEERS",
    "peer.add_device": "+ Lägg till enhet",
    "peer.connect_hint": (
        "Anslut tunneln för att visa peerinformation."
    ),
}

STRINGS.update({
    "add_tunnel.title": "Lägg till tunnel",
    "add_tunnel.prompt": "Namn på den nya tunneln:",
    "add_tunnel.ok": "OK",
    "add_tunnel.cancel": "Avbryt",

    "wizard.window_title": "Ny tunnel — {name}",
    "wizard.title": "Konfigurera en ny tunnel",
    "wizard.description": (
        "Ange grundläggande information. Binary Link Armor förbereder "
        "WireGuard-konfigurationen åt dig."
    ),

    "wizard.interface.title": "Den här enheten",
    "wizard.interface.help": (
        "Detta är adressen som enheten använder inom VPN-nätverket. "
        "Den tillhandahålls vanligtvis av VPN-administratören eller finns i serverkonfigurationen."
    ),
    "wizard.address.title": "VPN-adress för den här enheten",
    "wizard.address.placeholder": "t.ex. 10.10.0.2/24",
    "wizard.address.help": (
        "Detta är inte VPN-serverns adress. Det är den privata adress som tilldelats enheten i tunneln."
    ),

    "wizard.dns_mode.title": "Vilken DNS ska användas?",
    "wizard.dns_mode.system": "Använd systemets DNS",
    "wizard.dns_mode.custom": "Använd egen DNS",
    "wizard.dns_mode.system_help": (
        "Det enklaste valet. Systemet behåller sina nuvarande DNS-inställningar."
    ),
    "wizard.dns_mode.custom_help": (
        "Tunneln använder den DNS-server du anger."
    ),
    "wizard.dns.title": "Egen DNS-server",
    "wizard.dns.placeholder": "t.ex. 1.1.1.1",
    "wizard.dns.help": (
        "Ange adressen till DNS-servern som ska användas när tunneln är aktiv."
    ),

    "wizard.peer.title": "Fjärrsida",
    "wizard.peer.help": (
        "Detta är WireGuard-servern eller en annan enhet som du vill ansluta till."
    ),
    "wizard.public_key.title": "Publik nyckel för server / fjärrenhet",
    "wizard.public_key.placeholder": "klistra in WireGuard-nyckeln med 44 tecken",
    "wizard.public_key.help": (
        "Du behöver den publika nyckeln för enheten du vill ansluta till. "
        "Den får du vanligtvis från VPN-administratören eller från serverkonfigurationen."
    ),
    "wizard.endpoint.title": "Serveradress",
    "wizard.endpoint.placeholder": "t.ex. vpn.example.com:51820",
    "wizard.endpoint.help": (
        "Ange serverns värdnamn eller IP-adress och WireGuard-port."
    ),

    "wizard.routing.title": "Vad ska gå genom VPN?",
    "wizard.routing.remote": "Endast det valda nätverket",
    "wizard.routing.full": "All internettrafik",
    "wizard.routing.custom": "Anpassade inställningar",
    "wizard.routing.remote_help": (
        "Det vanligaste valet. Internet fungerar normalt och endast trafik till "
        "det valda nätverket går genom VPN."
    ),
    "wizard.routing.full_help": (
        "All IPv4- och IPv6-trafik skickas genom VPN."
    ),
    "wizard.routing.custom_help": "Läge för avancerade användare.",

    "wizard.allowed.title": "Fjärrnätverk",
    "wizard.allowed.placeholder": "t.ex. 10.10.0.0/24",
    "wizard.allowed.custom_placeholder": "t.ex. 10.10.0.0/24, 172.16.0.0/16",
    "wizard.allowed.help": (
        "Ange nätverket som är tillgängligt på andra sidan tunneln."
    ),
    "wizard.allowed.custom_help": (
        "Ange ett eller flera nätverk separerade med kommatecken."
    ),

    "wizard.keepalive.title": "Håll anslutningen aktiv bakom router/NAT",
    "wizard.keepalive.help": (
        "Rekommenderas för bärbara datorer, hemnätverk och mobila enheter. "
        "Binary Link Armor använder värdet 25 sekunder."
    ),

    "wizard.advanced": "Avancerat läge",
    "wizard.cancel": "Avbryt",
    "wizard.create": "Skapa tunnel",

    "wizard.validation.public_key": (
        "Den publika nyckeln måste vara en giltig WireGuard-nyckel med 44 tecken."
    ),
    "wizard.validation.endpoint": (
        "Ange en adress med port, t.ex. vpn.example.com:51820."
    ),
    "wizard.validation.allowed": (
        "Ange en giltig adress eller ett nätverk, t.ex. 10.10.0.0/24."
    ),
    "wizard.validation.keepalive": "Ange ett antal sekunder mellan 0 och 65535.",
    "wizard.validation.public_key_ok": "Den publika nyckeln verkar giltig.",
    "wizard.validation.endpoint_ok": "Serveradressen verkar giltig.",
    "wizard.validation.address_missing": (
        "Ange VPN-adressen för den här enheten, t.ex. 10.10.0.2/24."
    ),
    "wizard.validation.endpoint_missing": (
        "Ange serveradress och port, t.ex. vpn.example.com:51820."
    ),
    "wizard.validation.network_missing": (
        "Ange ett nätverk som är tillgängligt via VPN, t.ex. 10.10.0.0/24."
    ),
    "wizard.validation.dns_missing": (
        "Ange adressen till en DNS-server, t.ex. 1.1.1.1."
    ),

    "wizard.status.errors": "Fyll i eller korrigera de markerade fälten.",
    "wizard.status.warnings": (
        "Konfigurationen kan skapas, men kontrollera varningarna."
    ),
    "wizard.status.ready": "Konfigurationen är klar.",

    "wizard.advanced_title": "Ny tunnel — {name} — avancerat läge",
})

STRINGS.update({
    "device.window_title": "Lägg till enhet — {tunnel}",
    "device.title": "Lägg till enhet",
    "device.description": (
        "Skapa en ny peer för tunneln ”{tunnel}”. Binary Link Armor "
        "genererar nycklarna och QR-konfigurationen."
    ),
    "device.name.title": "Enhetsnamn",
    "device.name.placeholder": "t.ex. client-device",
    "device.name.help": (
        "Binary Link Armor använder detta namn för att identifiera enheten."
    ),
    "device.address.title": "Enhetens VPN-adress",
    "device.address.placeholder": "t.ex. 10.99.0.3/32",
    "device.address.help": (
        "En unik adress för den här enheten i WireGuard-tunneln."
    ),
    "device.endpoint.title": "Serverendpoint",
    "device.endpoint.placeholder": "t.ex. 192.168.0.150:51820",
    "device.endpoint.help": (
        "Adressen där enheten kan nå denna WireGuard-tunnel."
    ),
    "device.routing.title": "Vad ska gå genom VPN?",
    "device.routing.remote": "Endast den här tunnelns nätverk",
    "device.routing.full": "All internettrafik",
    "device.routing.custom": "Anpassade inställningar",
    "device.routing.default_help": (
        "Det säkraste valet för åtkomst till enheter i VPN-nätverket."
    ),
    "device.routing.remote_help": (
        "Endast trafik till det angivna nätverket går genom VPN."
    ),
    "device.routing.full_help": (
        "All IPv4- och IPv6-trafik från enheten dirigeras genom VPN."
    ),
    "device.routing.custom_help": (
        "Du kan ange flera nätverk separerade med kommatecken."
    ),
    "device.allowed.title": "Nätverk tillgängliga via VPN",
    "device.allowed.placeholder": "t.ex. 10.99.0.0/24",
    "device.allowed.help": (
        "Ange ett eller flera nätverk separerade med kommatecken."
    ),
    "device.dns.title": "DNS",
    "device.dns.system": "Ändra inte DNS",
    "device.dns.custom": "Egen DNS",
    "device.dns_server.title": "DNS-server",
    "device.dns_server.placeholder": "t.ex. 1.1.1.1",
    "device.dns_server.help": (
        "Valfri DNS som används vid anslutning genom denna tunnel."
    ),
    "device.keepalive.title": "Håll anslutningen aktiv bakom NAT",
    "device.keepalive.help": (
        "Rekommenderas för iPhone, iPad, bärbara datorer och mobila enheter. Värde: 25 s."
    ),
    "device.cancel": "Avbryt",
    "device.create": "Skapa enhet",
    "device.validation.name_missing": "Ange ett enhetsnamn.",
    "device.validation.address_missing": "Ange enhetens VPN-adress.",
    "device.validation.address_invalid": "Enhetsadressen är ogiltig.",
    "device.validation.endpoint_missing": "Ange serverendpoint.",
    "device.validation.endpoint_port": "Endpoint måste innehålla en port.",
    "device.validation.network_missing": "Ange ett nätverk som är tillgängligt via VPN.",
    "device.validation.dns_missing": "Ange DNS-serverns adress.",
    "device.status.ready": "Enhetskonfigurationen är klar.",

    "global.refreshing": "Uppdaterar…",
    "global.read_error": "Fel vid läsning av WireGuard",
    "global.active_tunnels.one": "{count} aktiv tunnel",
    "global.active_tunnels.other": "{count} aktiva tunnlar",

    "peer.active_empty": "Tunneln är aktiv men returnerade inga peers.",
    "peer.count.one": "{count} peer",
    "peer.count.other": "{count} peers",
    "peer.no_tunnel_selected": "Ingen tunnel vald.",
})

STRINGS.update({
    "config_editor.window_title": "Redigera konfiguration — {tunnel}",
    "config_editor.title": "Konfiguration: {tunnel}",
    "config_editor.description": (
        "Du redigerar WireGuard-konfigurationsfilen direkt. "
        "Privata nycklar är synliga i det här fönstret."
    ),
    "config_editor.checking": "Kontrollerar konfigurationen…",
    "config_editor.validate": "Kontrollera",
    "config_editor.cancel": "Avbryt",
    "config_editor.save": "Spara",

    "config_editor.unsaved": "Osparade ändringar",
    "config_editor.changed": (
        "Konfigurationen har ändrats — kör kontrollen."
    ),
    "config_editor.more": " (+{count} till)",

    "config_editor.valid_warning": (
        "Konfigurationen är giltig. Varning: {message}{suffix}"
    ),
    "config_editor.valid": "Konfigurationen är giltig.",

    "config_editor.invalid_title": "Ogiltig konfiguration",
    "config_editor.invalid_body": (
        "Konfigurationen innehåller fel. "
        "Åtgärda dem innan du sparar."
    ),

    "config_editor.discard_title": "Osparade ändringar",
    "config_editor.discard_body": (
        "Konfigurationen innehåller osparade ändringar.\n\n"
        "Är du säker på att du vill kasta dem?"
    ),
    "config_editor.discard": "Kasta",
    "config_editor.keep_editing": "Avbryt",
})

STRINGS.update({
    "qr.window_title": "WireGuard-konfiguration",
    "qr.heading": "Skanna koden i WireGuard-appen",
    "qr.help": (
        "Öppna WireGuard på din iPad eller iPhone, välj "
        "”Add a Tunnel” → ”Create from QR Code” och skanna koden."
    ),
    "qr.warning": (
        "Den här koden innehåller konfigurationens privata nyckel. "
        "Behandla den som ett lösenord."
    ),
    "qr.done": "Klar",
})

STRINGS.update({
    "peer_card.show_qr": "Visa QR",
    "peer_card.export": 'Exportera konfiguration',
    "peer_card.edit_peer": 'Edit peer',
    "peer_card.copy_public_key": 'Copy PublicKey',
    "peer_card.edit_peer_description": 'Edit the WireGuard parameters for this peer.',
    "peer_card.peer_not_found": "Peer was not found in the tunnel configuration.",
    "peer_card.revoke": 'Återkalla åtkomst',
    "peer_card.revoke_confirm": 'Återkalla åtkomsten för ”{name}”?',
    "peer_card.rename": 'Byt namn',
    "peer_card.rename_prompt": 'Nytt enhetsnamn:',
    "peer_card.endpoint": "SLUTPUNKT",
    "peer_card.allowed_ips": "TILLÅTNA IP-ADRESSER",
    "peer_card.public_key": "PUBLIK NYCKEL",
    "peer_card.handshake": "HANDSHAKE",

    "peer_card.no_handshake": "Ingen handshake",
    "peer_card.connected": "ANSLUTEN",
    "peer_card.inactive": "INAKTIV",
    "peer_card.revoked": 'ÅTKOMST ÅTERKALLAD',
    "peer_card.status_no_handshake": "INGEN HANDSHAKE",
    "peer_card.tunnel_disconnected": 'TUNNEL FRÅNKOPPLAD',

    "peer_card.seconds_ago": "för {count} s sedan",
    "peer_card.minutes_ago": "för {count} min sedan",
    "peer_card.hours_ago": "för {count} h sedan",
    "peer_card.days_ago": "för {count} d sedan",

    "peer_card.rx": "RX",
    "peer_card.tx": "TX",
})

STRINGS.update({
    "editor.no_changes_title": "Inga ändringar",
    "editor.no_changes_body": "Konfigurationen har inte ändrats.",

    "editor.active_title": "Aktiv tunnel",
    "editor.active_text": "Tunneln ”{tunnel}” är aktiv.",
    "editor.active_info": (
        "Tunneln måste startas om för att konfigurationsändringarna "
        "ska börja gälla."
    ),
    "editor.save_only": "Spara utan omstart",
    "editor.save_restart": "Spara och starta om",
    "editor.cancel": "Avbryt",

    "editor.restart_success_title": "Tunneln har startats om",
    "editor.restart_success_body": (
        "Konfigurationen har sparats och tunneln har startats om."
    ),
    "editor.previous_backup": (
        "\n\nSäkerhetskopia av föregående konfiguration:\n{path}"
    ),

    "editor.restart_failed_title": "Omstart av tunneln misslyckades",
    "editor.restart_failed_body": (
        "Konfigurationen sparades, men tunneln kunde inte startas om."
    ),
    "editor.restore_previous": "Återställ föregående konfiguration",
    "editor.close": "Stäng",

    "editor.restore_failed_title": "Konfigurationen kunde inte återställas",

    "editor.restored_title": "Konfiguration återställd",
    "editor.restored_body": "Föregående konfiguration har återställts.",
    "editor.recovery_backup": (
        "\n\nKonfigurationen som just återställdes skapades också en "
        "säkerhetskopia av:\n{path}"
    ),
    "editor.retry_restart": (
        "\n\nVill du försöka starta om tunneln igen?"
    ),

    "editor.still_down_title": "Tunneln är fortfarande inte tillgänglig",
    "editor.still_down_body": (
        "Föregående konfiguration återställdes, men tunneln kunde "
        "fortfarande inte startas om.\n\n{error}"
    ),
    "editor.restored_restarted_body": (
        "Föregående konfiguration återställdes och tunneln startades om."
    ),

    "editor.saved_title": "Konfiguration sparad",
    "editor.saved_body": "Konfigurationen har sparats.",
    "editor.backup_created": "\n\nSäkerhetskopia skapad:\n{path}",
    "editor.restart_pending": (
        "\n\nTunneln använder fortfarande den föregående konfigurationen. "
        "Ändringarna börjar gälla efter en omstart."
    ),
})

STRINGS.update({
    "tunnel.disconnected_status": "○ FRÅNKOPPLAD",
    "metric.handshake_title": "Handshake",
    "metric.handshake_description": "Senaste peer-aktivitet",
    "peer.section_title": "PEERS",
    "peer.connect_button": "Anslut",
    "peer.zero": "0 peers",

    "context.undo": "Ångra",
    "context.redo": "Gör om",
    "context.cut": "Klipp ut",
    "context.copy": "Kopiera",
    "context.paste": "Klistra in",
    "context.delete": "Ta bort",
    "context.select_all": "Markera allt",
})

STRINGS.update({
    "actions.name_empty": "Tunnelns namn får inte vara tomt.",
    "actions.name_invalid": (
        "Ogiltigt tunnelnamn.\n\n"
        "Endast bokstäver, siffror och följande tecken är tillåtna: _ . -\n"
        "Maximal längd: 15 tecken."
    ),
    "actions.name_exists": "Tunneln ”{name}” finns redan.",

    "actions.created_title": "Tunnel skapad",
    "actions.created_body": "Tunneln ”{name}” har skapats.",

    "actions.device_add_failed_title": "Enheten kunde inte läggas till",

    "actions.delete_title": "Ta bort tunnel",
    "actions.delete_active_body": (
        "En aktiv tunnel kan inte tas bort.\n\n"
        "Koppla från den först."
    ),
    "actions.delete_confirm_body": (
        "Är du säker på att du vill ta bort tunneln ”{tunnel}”?\n\n"
        "Konfigurationsfilen tas bort från /etc/wireguard."
    ),

    "actions.deleted_title": "Tunnel borttagen",
    "actions.deleted_body": "Tunneln ”{tunnel}” har tagits bort.",
})

STRINGS.update({
    'validation.tunnel_name': 'Tunnelns namn får endast innehålla bokstäver, siffror, punkter, understreck och bindestreck och måste vara 1 till 15 tecken långt.',
    'validation.interface_private_key_missing': 'Gränssnittets privata nyckel saknas.',
    'validation.interface_private_key_invalid': 'Den privata nyckeln är inte en giltig 32-byte WireGuard Base64-nyckel.',
    'validation.interface_address_missing': 'Gränssnittet har ingen IP-adress konfigurerad.',
    'validation.interface_address_invalid': 'Ogiltig gränssnittsadress: {address}',
    'validation.interface_dns_invalid': 'Ogiltig DNS-server: {dns}',
    'validation.interface_listen_port': 'ListenPort måste vara ett tal mellan 1 och 65535.',
    'validation.interface_mtu': 'MTU måste vara ett tal mellan 576 och 65535.',
    'validation.peer_public_key_missing': 'Peer {peer}: publik nyckel saknas.',
    'validation.peer_public_key_invalid': 'Peer {peer}: den publika nyckeln har ett ogiltigt format.',
    'validation.peer_preshared_key_invalid': 'Peer {peer}: PresharedKey har ett ogiltigt format.',
    'validation.peer_allowed_missing': 'Peer {peer}: AllowedIPs saknas.',
    'validation.peer_allowed_invalid': 'Peer {peer}: ogiltig AllowedIPs: {value}',
    'validation.peer_endpoint_invalid': 'Peer {peer}: endpoint måste ha formatet host:port eller [IPv6]:port.',
    'validation.peer_keepalive_invalid': 'Peer {peer}: PersistentKeepalive måste vara ett tal mellan 0 och 65535.',
    'parser.interface_duplicate': 'Konfigurationen får endast innehålla en [Interface]-sektion.',
    'parser.interface_before_peer': '[Interface]-sektionen måste komma före [Peer]-sektionerna.',
    'parser.peer_before_interface': 'En [Peer]-sektion får inte komma före [Interface]-sektionen.',
    'parser.unknown_section': 'Okänd sektion [{section}].',
    'parser.option_outside_section': 'Alternativet ligger utanför en sektion.',
    'parser.interface_missing': 'Den obligatoriska [Interface]-sektionen saknas.',
    'parser.section_header_invalid': 'Ogiltig sektionsrubrik.',
    'parser.section_name_empty': 'Sektionsnamnet är tomt.',
    'parser.option_expected': 'Ett alternativ i formatet Nyckel = Värde förväntades.',
    'parser.option_name_empty': 'Alternativets namn är tomt.',
    'parser.line_error': 'Rad {line}: {message}',
})

STRINGS.update({
    'backend.invalid_tunnel_name': 'Ogiltigt tunnelnamn.',
    'backend.timeout': 'Auktoriseringen eller åtgärden överskred tidsgränsen.',
    'backend.pkexec_missing': 'Programmet pkexec hittades inte.',
    'backend.authorization_cancelled': 'Auktoriseringen avbröts.',
    'backend.authorization_failed': 'Auktoriseringen misslyckades.',
    'backend.helper_no_response': 'Hjälpprogrammet returnerade inget svar.',
    'backend.helper_invalid_json': 'Hjälpprogrammet returnerade ett ogiltigt svar.',
    'backend.helper_invalid_format': 'Hjälpprogrammet returnerade ett svar i ogiltigt format.',
    'backend.operation_failed': 'Åtgärden misslyckades.',
    'backend.invalid_tunnel_list': 'Hjälpprogrammet returnerade en ogiltig tunnellista.',
    'backend.invalid_snapshot': 'Hjälpprogrammet returnerade en ogiltig snapshot.',
    'backend.config_missing': 'Hjälpprogrammet returnerade inget konfigurationsinnehåll.',
    'backend.private_key_generate_failed': 'Det gick inte att generera WireGuard-privatnyckeln.',
    'backend.genkey_failed': 'Kommandot wg genkey misslyckades.',
    'backend.genkey_empty': 'wg genkey returnerade en tom nyckel.',
    'backend.private_key_empty': 'Privatnyckeln får inte vara tom.',
    'backend.public_key_generate_failed': 'Det gick inte att härleda den publika nyckeln.',
    'backend.pubkey_failed': 'Kommandot wg pubkey misslyckades.',
    'backend.pubkey_empty': 'wg pubkey returnerade en tom nyckel.',
    'backend.config_empty': 'Konfigurationen får inte vara tom.',
    'backend.config_nul': 'Konfigurationen innehåller ett förbjudet NUL-tecken.',
    'backend.invalid_backup_name': 'Ogiltigt namn på säkerhetskopiefil.',
    'client_store.client_exists': 'Klienten ”{name}” är redan sparad.',
    'provisioning.server_private_key_missing': 'Serverkonfigurationen innehåller inte PrivateKey.',
    'serializer.unsupported_line_type': 'Radtypen stöds inte: {kind}',
    'error.with_detail': '{message}\n\nDetaljer: {detail}',
})
