STRINGS = {
    "language.name": "Nederlands",

    "app.subtitle": "Veilige tunnelbediening",
    "app.checking": "Controleren…",
    "global.no_active_tunnels": "○ Geen actieve tunnels",

    "sidebar.tunnels": "TUNNELS",
    "sidebar.add_tunnel": "+ Tunnel toevoegen",
    "sidebar.refresh": "Vernieuwen",

    "tunnel.active": "● INTERFACE ACTIEF",
    "tunnel.active_description": "De WireGuard-interface is actief.",
    "tunnel.disconnected": "○ VERBROKEN",
    "tunnel.disconnected_description": "De tunnel is momenteel uitgeschakeld.",
    "tunnel.select": "Selecteer een tunnel",
    "tunnel.select_help": "Selecteer een tunnel uit de lijst aan de linkerkant.",
    "tunnel.connect": "Verbinden",
    "tunnel.disconnect": "Verbinding verbreken",
    "tunnel.card_active": "Actief",
    "tunnel.card_disconnected": "Verbroken",
    "tunnel.edit": "Configuratie bewerken",
    "tunnel.delete": "Tunnel verwijderen",

    "metric.address_title": "Adres",
    "metric.handshake_title": "Handshake",
    "metric.rx_title": "Ontvangen",
    "metric.tx_title": "Verzonden",

    "metric.address": "Interfaceadres",
    "metric.handshake": "Laatste peeractiviteit",
    "metric.rx": "Ontvangen gegevens",
    "metric.tx": "Verzonden gegevens",

    "peer.heading": "PEERS",
    "peer.add_device": "+ Apparaat toevoegen",
    "peer.connect_hint": (
        "Verbind de tunnel om peerinformatie weer te geven."
    ),
}

STRINGS.update({
    "add_tunnel.title": "Tunnel toevoegen",
    "add_tunnel.prompt": "Naam van de nieuwe tunnel:",
    "add_tunnel.ok": "OK",
    "add_tunnel.cancel": "Annuleren",

    "wizard.window_title": "Nieuwe tunnel — {name}",
    "wizard.title": "Nieuwe tunnel configureren",
    "wizard.description": (
        "Voer de basisgegevens in. Binary Link Armor maakt de "
        "WireGuard-configuratie voor je klaar."
    ),

    "wizard.interface.title": "Dit apparaat",
    "wizard.interface.help": (
        "Dit is het adres dat dit apparaat binnen de VPN gebruikt. "
        "Je ontvangt het meestal van de VPN-beheerder of vindt het "
        "in de serverconfiguratie."
    ),
    "wizard.address.title": "VPN-adres van dit apparaat",
    "wizard.address.placeholder": "bijv. 10.10.0.2/24",
    "wizard.address.help": (
        "Dit is niet het adres van de VPN-server. Het is het privé-adres "
        "dat aan dit apparaat binnen de tunnel is toegewezen."
    ),

    "wizard.dns_mode.title": "Welke DNS moet worden gebruikt?",
    "wizard.dns_mode.system": "Systeem-DNS gebruiken",
    "wizard.dns_mode.custom": "Aangepaste DNS gebruiken",
    "wizard.dns_mode.system_help": (
        "De eenvoudigste optie. Het systeem behoudt de huidige DNS-instellingen."
    ),
    "wizard.dns_mode.custom_help": (
        "De tunnel gebruikt de DNS-server die je opgeeft."
    ),
    "wizard.dns.title": "Aangepaste DNS-server",
    "wizard.dns.placeholder": "bijv. 1.1.1.1",
    "wizard.dns.help": (
        "Voer het adres in van de DNS-server die gebruikt moet worden zolang de tunnel actief is."
    ),

    "wizard.peer.title": "Externe zijde",
    "wizard.peer.help": (
        "Dit is de WireGuard-server of een ander apparaat waarmee je "
        "de verbinding wilt opzetten."
    ),
    "wizard.public_key.title": "Publieke sleutel van server / extern apparaat",
    "wizard.public_key.placeholder": "plak de WireGuard-sleutel van 44 tekens",
    "wizard.public_key.help": (
        "Je hebt de publieke sleutel nodig van het apparaat waarmee je wilt verbinden. "
        "Je krijgt deze meestal van de VPN-beheerder of vindt hem in de serverconfiguratie."
    ),
    "wizard.endpoint.title": "Serveradres",
    "wizard.endpoint.placeholder": "bijv. vpn.example.com:51820",
    "wizard.endpoint.help": (
        "Voer de hostnaam of het IP-adres van de server en de WireGuard-poort in."
    ),

    "wizard.routing.title": "Wat moet via de VPN lopen?",
    "wizard.routing.remote": "Alleen het geselecteerde netwerk",
    "wizard.routing.full": "Al het internetverkeer",
    "wizard.routing.custom": "Aangepaste instellingen",
    "wizard.routing.remote_help": (
        "De meest gebruikelijke optie. Internet werkt normaal en alleen verkeer "
        "naar het geselecteerde netwerk loopt via de VPN."
    ),
    "wizard.routing.full_help": (
        "Al het IPv4- en IPv6-verkeer wordt via de VPN gestuurd."
    ),
    "wizard.routing.custom_help": "Modus voor gevorderde gebruikers.",

    "wizard.allowed.title": "Extern netwerk",
    "wizard.allowed.placeholder": "bijv. 10.10.0.0/24",
    "wizard.allowed.custom_placeholder": "bijv. 10.10.0.0/24, 172.16.0.0/16",
    "wizard.allowed.help": (
        "Voer het netwerk in dat aan de andere kant van de tunnel beschikbaar is."
    ),
    "wizard.allowed.custom_help": (
        "Voer één of meer netwerken in, gescheiden door komma's."
    ),

    "wizard.keepalive.title": "Verbinding actief houden achter router/NAT",
    "wizard.keepalive.help": (
        "Aanbevolen voor laptops, thuisnetwerken en mobiele apparaten. "
        "Binary Link Armor gebruikt een waarde van 25 seconden."
    ),

    "wizard.advanced": "Geavanceerde modus",
    "wizard.cancel": "Annuleren",
    "wizard.create": "Tunnel maken",

    "wizard.validation.public_key": (
        "De publieke sleutel moet een geldige WireGuard-sleutel van 44 tekens zijn."
    ),
    "wizard.validation.endpoint": (
        "Voer een adres met poort in, bijv. vpn.example.com:51820."
    ),
    "wizard.validation.allowed": (
        "Voer een geldig adres of netwerk in, bijv. 10.10.0.0/24."
    ),
    "wizard.validation.keepalive": "Voer een aantal seconden tussen 0 en 65535 in.",
    "wizard.validation.public_key_ok": "De publieke sleutel lijkt geldig.",
    "wizard.validation.endpoint_ok": "Het serveradres lijkt geldig.",
    "wizard.validation.address_missing": (
        "Voer het VPN-adres van dit apparaat in, bijv. 10.10.0.2/24."
    ),
    "wizard.validation.endpoint_missing": (
        "Voer het serveradres en de poort in, bijv. vpn.example.com:51820."
    ),
    "wizard.validation.network_missing": (
        "Voer een via de VPN bereikbaar netwerk in, bijv. 10.10.0.0/24."
    ),
    "wizard.validation.dns_missing": (
        "Voer het adres van een DNS-server in, bijv. 1.1.1.1."
    ),

    "wizard.status.errors": "Vul de gemarkeerde velden in of corrigeer ze.",
    "wizard.status.warnings": (
        "De configuratie kan worden gemaakt, maar controleer de waarschuwingen."
    ),
    "wizard.status.ready": "De configuratie is gereed.",

    "wizard.advanced_title": "Nieuwe tunnel — {name} — geavanceerde modus",
})

STRINGS.update({
    "device.window_title": "Apparaat toevoegen — {tunnel}",
    "device.title": "Apparaat toevoegen",
    "device.description": (
        "Maak een nieuwe peer voor tunnel ‘{tunnel}’. Binary Link Armor "
        "genereert de sleutels en QR-configuratie."
    ),
    "device.name.title": "Apparaatnaam",
    "device.name.placeholder": "bijv. client-device",
    "device.name.help": (
        "Binary Link Armor gebruikt deze naam om het apparaat te identificeren."
    ),
    "device.address.title": "VPN-adres van het apparaat",
    "device.address.placeholder": "bijv. 10.99.0.3/32",
    "device.address.help": (
        "Een uniek adres voor dit apparaat binnen de WireGuard-tunnel."
    ),
    "device.endpoint.title": "Serverendpoint",
    "device.endpoint.placeholder": "bijv. 192.168.0.150:51820",
    "device.endpoint.help": (
        "Het adres waarop het apparaat deze WireGuard-tunnel kan bereiken."
    ),
    "device.routing.title": "Wat moet via de VPN lopen?",
    "device.routing.remote": "Alleen het netwerk van deze tunnel",
    "device.routing.full": "Al het internetverkeer",
    "device.routing.custom": "Aangepaste instellingen",
    "device.routing.default_help": (
        "De veiligste optie voor toegang tot apparaten op het VPN-netwerk."
    ),
    "device.routing.remote_help": (
        "Alleen verkeer naar het opgegeven netwerk gaat via de VPN."
    ),
    "device.routing.full_help": (
        "Al het IPv4- en IPv6-verkeer van het apparaat wordt via de VPN geleid."
    ),
    "device.routing.custom_help": (
        "Je kunt meerdere netwerken invoeren, gescheiden door komma's."
    ),
    "device.allowed.title": "Netwerken beschikbaar via de VPN",
    "device.allowed.placeholder": "bijv. 10.99.0.0/24",
    "device.allowed.help": (
        "Voer één of meer netwerken in, gescheiden door komma's."
    ),
    "device.dns.title": "DNS",
    "device.dns.system": "DNS niet wijzigen",
    "device.dns.custom": "Aangepaste DNS",
    "device.dns_server.title": "DNS-server",
    "device.dns_server.placeholder": "bijv. 1.1.1.1",
    "device.dns_server.help": (
        "Optionele DNS die wordt gebruikt tijdens verbinding via deze tunnel."
    ),
    "device.keepalive.title": "Verbinding actief houden achter NAT",
    "device.keepalive.help": (
        "Aanbevolen voor iPhone, iPad, laptops en mobiele apparaten. Waarde: 25 s."
    ),
    "device.cancel": "Annuleren",
    "device.create": "Apparaat maken",
    "device.validation.name_missing": "Voer een apparaatnaam in.",
    "device.validation.address_missing": "Voer het VPN-adres van het apparaat in.",
    "device.validation.address_invalid": "Het apparaatadres is ongeldig.",
    "device.validation.endpoint_missing": "Voer het serverendpoint in.",
    "device.validation.endpoint_port": "Het endpoint moet een poort bevatten.",
    "device.validation.network_missing": "Voer een netwerk in dat via de VPN beschikbaar is.",
    "device.validation.dns_missing": "Voer het adres van de DNS-server in.",
    "device.status.ready": "De apparaatconfiguratie is gereed.",

    "global.refreshing": "Vernieuwen…",
    "global.read_error": "Fout bij het lezen van WireGuard",
    "global.active_tunnels.one": "{count} actieve tunnel",
    "global.active_tunnels.other": "{count} actieve tunnels",

    "peer.active_empty": "De tunnel is actief, maar heeft geen peers teruggegeven.",
    "peer.count.one": "{count} peer",
    "peer.count.other": "{count} peers",
    "peer.no_tunnel_selected": "Geen tunnel geselecteerd.",
})

STRINGS.update({
    "config_editor.window_title": "Configuratie bewerken — {tunnel}",
    "config_editor.title": "Configuratie: {tunnel}",
    "config_editor.description": (
        "Je bewerkt het WireGuard-configuratiebestand rechtstreeks. "
        "Privésleutels zijn zichtbaar in dit venster."
    ),
    "config_editor.checking": "Configuratie controleren…",
    "config_editor.validate": "Controleren",
    "config_editor.cancel": "Annuleren",
    "config_editor.save": "Opslaan",

    "config_editor.unsaved": "Niet-opgeslagen wijzigingen",
    "config_editor.changed": (
        "De configuratie is gewijzigd — voer de controle uit."
    ),
    "config_editor.more": " (+{count} meer)",

    "config_editor.valid_warning": (
        "De configuratie is geldig. Waarschuwing: {message}{suffix}"
    ),
    "config_editor.valid": "De configuratie is geldig.",

    "config_editor.invalid_title": "Ongeldige configuratie",
    "config_editor.invalid_body": (
        "De configuratie bevat fouten. "
        "Corrigeer deze voordat je opslaat."
    ),

    "config_editor.discard_title": "Niet-opgeslagen wijzigingen",
    "config_editor.discard_body": (
        "De configuratie bevat niet-opgeslagen wijzigingen.\n\n"
        "Weet je zeker dat je deze wilt verwijderen?"
    ),
    "config_editor.discard": "Verwijderen",
    "config_editor.keep_editing": "Annuleren",
})

STRINGS.update({
    "qr.window_title": "WireGuard-configuratie",
    "qr.heading": "Scan de code in de WireGuard-app",
    "qr.help": (
        "Open WireGuard op je iPad of iPhone, kies "
        "‘Add a Tunnel’ → ‘Create from QR Code’ en scan de code."
    ),
    "qr.warning": (
        "Deze code bevat de privésleutel van de configuratie. "
        "Behandel deze als een wachtwoord."
    ),
    "qr.done": "Gereed",
})

STRINGS.update({
    "peer_card.show_qr": "QR tonen",
    "peer_card.export": 'Configuratie exporteren',
    "peer_card.edit_peer": 'Peer bewerken',
    "peer_card.copy_public_key": 'PublicKey kopiëren',
    "peer_card.edit_peer_description": 'Bewerk de WireGuard-parameters van deze peer.',
    "peer_card.peer_not_found": "Peer was not found in the tunnel configuration.",
    "peer_card.revoke": 'Toegang intrekken',
    "peer_card.revoke_confirm": 'Toegang voor ‘{name}’ intrekken?',
    "peer_card.rename": 'Naam wijzigen',
    "peer_card.rename_prompt": 'Nieuwe apparaatnaam:',
    "peer_card.endpoint": "EINDPUNT",
    "peer_card.allowed_ips": "TOEGESTANE IP'S",
    "peer_card.public_key": "OPENBARE SLEUTEL",
    "peer_card.handshake": "HANDSHAKE",

    "peer_card.no_handshake": "Geen handshake",
    "peer_card.connected": "VERBONDEN",
    "peer_card.inactive": "INACTIEF",
    "peer_card.revoked": 'TOEGANG INGETROKKEN',
    "peer_card.status_no_handshake": "GEEN HANDSHAKE",
    "peer_card.tunnel_disconnected": 'TUNNEL VERBROKEN',

    "peer_card.seconds_ago": "{count} s geleden",
    "peer_card.minutes_ago": "{count} min geleden",
    "peer_card.hours_ago": "{count} u geleden",
    "peer_card.days_ago": "{count} d geleden",

    "peer_card.rx": "RX",
    "peer_card.tx": "TX",
})

STRINGS.update({
    "editor.no_changes_title": "Geen wijzigingen",
    "editor.no_changes_body": "De configuratie is niet gewijzigd.",

    "editor.active_title": "Actieve tunnel",
    "editor.active_text": "Tunnel ‘{tunnel}’ is actief.",
    "editor.active_info": (
        "De tunnel moet opnieuw worden gestart voordat de wijzigingen "
        "in de configuratie van kracht worden."
    ),
    "editor.save_only": "Opslaan zonder opnieuw te starten",
    "editor.save_restart": "Opslaan en opnieuw starten",
    "editor.cancel": "Annuleren",

    "editor.restart_success_title": "Tunnel opnieuw gestart",
    "editor.restart_success_body": (
        "De configuratie is opgeslagen en de tunnel is opnieuw gestart."
    ),
    "editor.previous_backup": (
        "\n\nBack-up van de vorige configuratie:\n{path}"
    ),

    "editor.restart_failed_title": "Opnieuw starten van tunnel mislukt",
    "editor.restart_failed_body": (
        "De configuratie is opgeslagen, maar de tunnel kon niet "
        "opnieuw worden gestart."
    ),
    "editor.restore_previous": "Vorige configuratie herstellen",
    "editor.close": "Sluiten",

    "editor.restore_failed_title": "Configuratie kon niet worden hersteld",

    "editor.restored_title": "Configuratie hersteld",
    "editor.restored_body": "De vorige configuratie is hersteld.",
    "editor.recovery_backup": (
        "\n\nVan de configuratie die zojuist is teruggedraaid, is ook "
        "een back-up gemaakt:\n{path}"
    ),
    "editor.retry_restart": (
        "\n\nWil je opnieuw proberen de tunnel te starten?"
    ),

    "editor.still_down_title": "Tunnel is nog steeds niet beschikbaar",
    "editor.still_down_body": (
        "De vorige configuratie is hersteld, maar het opnieuw starten "
        "van de tunnel is nog steeds mislukt.\n\n{error}"
    ),
    "editor.restored_restarted_body": (
        "De vorige configuratie is hersteld en de tunnel is opnieuw gestart."
    ),

    "editor.saved_title": "Configuratie opgeslagen",
    "editor.saved_body": "De configuratie is opgeslagen.",
    "editor.backup_created": "\n\nBack-up gemaakt:\n{path}",
    "editor.restart_pending": (
        "\n\nDe tunnel gebruikt nog steeds de vorige configuratie. "
        "De wijzigingen worden van kracht na een herstart."
    ),
})

STRINGS.update({
    "tunnel.disconnected_status": "○ VERBROKEN",
    "metric.handshake_title": "Handshake",
    "metric.handshake_description": "Laatste peeractiviteit",
    "peer.section_title": "PEERS",
    "peer.connect_button": "Verbinden",
    "peer.zero": "0 peers",

    "context.undo": "Ongedaan maken",
    "context.redo": "Opnieuw",
    "context.cut": "Knippen",
    "context.copy": "Kopiëren",
    "context.paste": "Plakken",
    "context.delete": "Verwijderen",
    "context.select_all": "Alles selecteren",
})

STRINGS.update({
    "actions.name_empty": "De tunnelnaam mag niet leeg zijn.",
    "actions.name_invalid": (
        "Ongeldige tunnelnaam.\n\n"
        "Alleen letters, cijfers en de volgende tekens zijn toegestaan: _ . -\n"
        "Maximale lengte: 15 tekens."
    ),
    "actions.name_exists": "Tunnel “{name}” bestaat al.",

    "actions.created_title": "Tunnel aangemaakt",
    "actions.created_body": "Tunnel “{name}” is aangemaakt.",

    "actions.device_add_failed_title": "Apparaat kon niet worden toegevoegd",

    "actions.delete_title": "Tunnel verwijderen",
    "actions.delete_active_body": (
        "Een actieve tunnel kan niet worden verwijderd.\n\n"
        "Verbreek eerst de verbinding."
    ),
    "actions.delete_confirm_body": (
        "Weet je zeker dat je tunnel “{tunnel}” wilt verwijderen?\n\n"
        "Het configuratiebestand wordt verwijderd uit /etc/wireguard."
    ),

    "actions.deleted_title": "Tunnel verwijderd",
    "actions.deleted_body": "Tunnel “{tunnel}” is verwijderd.",
})

STRINGS.update({
    'validation.tunnel_name': 'De tunnelnaam mag alleen letters, cijfers, punten, underscores en koppeltekens bevatten en moet 1 tot 15 tekens lang zijn.',
    'validation.interface_private_key_missing': 'De privésleutel van de interface ontbreekt.',
    'validation.interface_private_key_invalid': 'De privésleutel is geen geldige 32-byte WireGuard Base64-sleutel.',
    'validation.interface_address_missing': 'Voor de interface is geen IP-adres ingesteld.',
    'validation.interface_address_invalid': 'Ongeldig interfaceadres: {address}',
    'validation.interface_dns_invalid': 'Ongeldige DNS-server: {dns}',
    'validation.interface_listen_port': 'ListenPort moet een getal van 1 tot 65535 zijn.',
    'validation.interface_mtu': 'MTU moet een getal van 576 tot 65535 zijn.',
    'validation.peer_public_key_missing': 'Peer {peer}: de publieke sleutel ontbreekt.',
    'validation.peer_public_key_invalid': 'Peer {peer}: de publieke sleutel heeft een ongeldig formaat.',
    'validation.peer_preshared_key_invalid': 'Peer {peer}: PresharedKey heeft een ongeldig formaat.',
    'validation.peer_allowed_missing': 'Peer {peer}: AllowedIPs ontbreekt.',
    'validation.peer_allowed_invalid': 'Peer {peer}: ongeldige AllowedIPs: {value}',
    'validation.peer_endpoint_invalid': 'Peer {peer}: het endpoint moet de indeling host:port of [IPv6]:port hebben.',
    'validation.peer_keepalive_invalid': 'Peer {peer}: PersistentKeepalive moet een getal van 0 tot 65535 zijn.',
    'parser.interface_duplicate': 'De configuratie mag slechts één sectie [Interface] bevatten.',
    'parser.interface_before_peer': 'De sectie [Interface] moet vóór de secties [Peer] staan.',
    'parser.peer_before_interface': 'Een sectie [Peer] mag niet vóór de sectie [Interface] staan.',
    'parser.unknown_section': 'Onbekende sectie [{section}].',
    'parser.option_outside_section': 'De optie bevindt zich buiten een sectie.',
    'parser.interface_missing': 'De vereiste sectie [Interface] ontbreekt.',
    'parser.section_header_invalid': 'Ongeldige sectiekop.',
    'parser.section_name_empty': 'De sectienaam is leeg.',
    'parser.option_expected': 'Er werd een optie verwacht in de vorm Sleutel = Waarde.',
    'parser.option_name_empty': 'De optienaam is leeg.',
    'parser.line_error': 'Regel {line}: {message}',
})

STRINGS.update({
    'backend.invalid_tunnel_name': 'Ongeldige tunnelnaam.',
    'backend.timeout': 'Autorisatie of bewerking heeft de time-out overschreden.',
    'backend.pkexec_missing': 'Het programma pkexec is niet gevonden.',
    'backend.authorization_cancelled': 'De autorisatie is geannuleerd.',
    'backend.authorization_failed': 'De autorisatie is mislukt.',
    'backend.helper_no_response': 'De helper heeft geen antwoord geretourneerd.',
    'backend.helper_invalid_json': 'De helper heeft een ongeldig antwoord geretourneerd.',
    'backend.helper_invalid_format': 'De helper heeft een antwoord met een ongeldig formaat geretourneerd.',
    'backend.operation_failed': 'De bewerking is mislukt.',
    'backend.invalid_tunnel_list': 'De helper heeft een ongeldige tunnellijst geretourneerd.',
    'backend.invalid_snapshot': 'De helper heeft een ongeldige snapshot geretourneerd.',
    'backend.config_missing': 'De helper heeft geen configuratie-inhoud geretourneerd.',
    'backend.private_key_generate_failed': 'De WireGuard-privésleutel kon niet worden gegenereerd.',
    'backend.genkey_failed': 'De opdracht wg genkey is mislukt.',
    'backend.genkey_empty': 'wg genkey heeft een lege sleutel geretourneerd.',
    'backend.private_key_empty': 'De privésleutel mag niet leeg zijn.',
    'backend.public_key_generate_failed': 'De publieke sleutel kon niet worden afgeleid.',
    'backend.pubkey_failed': 'De opdracht wg pubkey is mislukt.',
    'backend.pubkey_empty': 'wg pubkey heeft een lege sleutel geretourneerd.',
    'backend.config_empty': 'De configuratie mag niet leeg zijn.',
    'backend.config_nul': 'De configuratie bevat een verboden NUL-teken.',
    'backend.invalid_backup_name': 'Ongeldige naam van back-upbestand.',
    'client_store.client_exists': 'Client ‘{name}’ is al opgeslagen.',
    'provisioning.server_private_key_missing': 'De serverconfiguratie bevat geen PrivateKey.',
    'serializer.unsupported_line_type': 'Niet-ondersteund regeltype: {kind}',
    'error.with_detail': '{message}\n\nDetails: {detail}',
})
