STRINGS = {
    "language.name": "Italiano",

    "app.subtitle": "Controllo sicuro dei tunnel",
    "app.checking": "Verifica in corso…",
    "global.no_active_tunnels": "○ Nessun tunnel attivo",

    "sidebar.tunnels": "TUNNEL",
    "sidebar.add_tunnel": "+ Aggiungi tunnel",
    "sidebar.refresh": "Aggiorna",

    "tunnel.active": "● INTERFACCIA ATTIVA",
    "tunnel.active_description": "L’interfaccia WireGuard è attiva.",
    "tunnel.disconnected": "○ DISCONNESSO",
    "tunnel.disconnected_description": "Il tunnel è attualmente disattivato.",
    "tunnel.select": "Seleziona un tunnel",
    "tunnel.select_help": "Seleziona un tunnel dall’elenco a sinistra.",
    "tunnel.connect": "Connetti",
    "tunnel.disconnect": "Disconnetti",
    "tunnel.card_active": "Attivo",
    "tunnel.card_disconnected": "Disconnesso",
    "tunnel.edit": "Modifica configurazione",
    "tunnel.delete": "Elimina tunnel",

    "metric.address_title": "Indirizzo",
    "metric.handshake_title": "Handshake",
    "metric.rx_title": "Ricevuti",
    "metric.tx_title": "Inviati",

    "metric.address": "Indirizzo interfaccia",
    "metric.handshake": "Ultima attività dei peer",
    "metric.rx": "Dati ricevuti",
    "metric.tx": "Dati inviati",

    "peer.heading": "PEERS",
    "peer.add_device": "+ Aggiungi dispositivo",
    "peer.connect_hint": (
        "Connetti il tunnel per visualizzare le informazioni sui peer."
    ),
}

STRINGS.update({
    "add_tunnel.title": "Aggiungi tunnel",
    "add_tunnel.prompt": "Nome del nuovo tunnel:",
    "add_tunnel.ok": "OK",
    "add_tunnel.cancel": "Annulla",

    "wizard.window_title": "Nuovo tunnel — {name}",
    "wizard.title": "Configura un nuovo tunnel",
    "wizard.description": (
        "Inserisci le informazioni di base. Binary Link Armor preparerà "
        "la configurazione WireGuard per te."
    ),

    "wizard.interface.title": "Questo dispositivo",
    "wizard.interface.help": (
        "Questo è l'indirizzo che il dispositivo utilizzerà all'interno della VPN. "
        "Di solito viene fornito dall'amministratore VPN o si trova nella "
        "configurazione del server."
    ),
    "wizard.address.title": "Indirizzo VPN di questo dispositivo",
    "wizard.address.placeholder": "es. 10.10.0.2/24",
    "wizard.address.help": (
        "Non è l'indirizzo del server VPN. È l'indirizzo privato assegnato "
        "a questo dispositivo all'interno del tunnel."
    ),

    "wizard.dns_mode.title": "Quale DNS utilizzare?",
    "wizard.dns_mode.system": "Usa DNS di sistema",
    "wizard.dns_mode.custom": "Usa DNS personalizzato",
    "wizard.dns_mode.system_help": (
        "L'opzione più semplice. Il sistema manterrà le impostazioni DNS correnti."
    ),
    "wizard.dns_mode.custom_help": (
        "Il tunnel utilizzerà il server DNS specificato."
    ),
    "wizard.dns.title": "Server DNS personalizzato",
    "wizard.dns.placeholder": "es. 1.1.1.1",
    "wizard.dns.help": (
        "Inserisci l'indirizzo del server DNS da utilizzare mentre il tunnel è attivo."
    ),

    "wizard.peer.title": "Estremità remota",
    "wizard.peer.help": (
        "È il server WireGuard o un altro dispositivo con cui vuoi "
        "stabilire la connessione."
    ),
    "wizard.public_key.title": "Chiave pubblica del server / dispositivo remoto",
    "wizard.public_key.placeholder": "incolla la chiave WireGuard di 44 caratteri",
    "wizard.public_key.help": (
        "È necessaria la chiave pubblica del dispositivo a cui vuoi connetterti. "
        "Di solito viene fornita dall'amministratore VPN o si trova nella "
        "configurazione del server."
    ),
    "wizard.endpoint.title": "Indirizzo del server",
    "wizard.endpoint.placeholder": "es. vpn.example.com:51820",
    "wizard.endpoint.help": (
        "Inserisci il nome host o l'indirizzo IP del server e la porta WireGuard."
    ),

    "wizard.routing.title": "Cosa deve passare attraverso la VPN?",
    "wizard.routing.remote": "Solo la rete selezionata",
    "wizard.routing.full": "Tutto il traffico Internet",
    "wizard.routing.custom": "Impostazioni personalizzate",
    "wizard.routing.remote_help": (
        "L'opzione più comune. Internet funziona normalmente e solo il traffico "
        "verso la rete selezionata passa attraverso la VPN."
    ),
    "wizard.routing.full_help": (
        "Tutto il traffico IPv4 e IPv6 verrà inviato attraverso la VPN."
    ),
    "wizard.routing.custom_help": "Modalità per utenti avanzati.",

    "wizard.allowed.title": "Rete remota",
    "wizard.allowed.placeholder": "es. 10.10.0.0/24",
    "wizard.allowed.custom_placeholder": "es. 10.10.0.0/24, 172.16.0.0/16",
    "wizard.allowed.help": (
        "Inserisci la rete disponibile all'altra estremità del tunnel."
    ),
    "wizard.allowed.custom_help": (
        "Inserisci una o più reti separate da virgole."
    ),

    "wizard.keepalive.title": "Mantieni attiva la connessione dietro router/NAT",
    "wizard.keepalive.help": (
        "Consigliato per portatili, reti domestiche e dispositivi mobili. "
        "Binary Link Armor utilizzerà un valore di 25 secondi."
    ),

    "wizard.advanced": "Modalità avanzata",
    "wizard.cancel": "Annulla",
    "wizard.create": "Crea tunnel",

    "wizard.validation.public_key": (
        "La chiave pubblica deve essere una chiave WireGuard valida di 44 caratteri."
    ),
    "wizard.validation.endpoint": (
        "Inserisci un indirizzo con porta, es. vpn.example.com:51820."
    ),
    "wizard.validation.allowed": (
        "Inserisci un indirizzo o una rete valida, es. 10.10.0.0/24."
    ),
    "wizard.validation.keepalive": "Inserisci un numero di secondi da 0 a 65535.",
    "wizard.validation.public_key_ok": "La chiave pubblica sembra valida.",
    "wizard.validation.endpoint_ok": "L'indirizzo del server sembra valido.",
    "wizard.validation.address_missing": (
        "Inserisci l'indirizzo VPN di questo dispositivo, es. 10.10.0.2/24."
    ),
    "wizard.validation.endpoint_missing": (
        "Inserisci l'indirizzo e la porta del server, es. vpn.example.com:51820."
    ),
    "wizard.validation.network_missing": (
        "Inserisci una rete raggiungibile tramite VPN, es. 10.10.0.0/24."
    ),
    "wizard.validation.dns_missing": (
        "Inserisci l'indirizzo di un server DNS, es. 1.1.1.1."
    ),

    "wizard.status.errors": "Completa o correggi i campi evidenziati.",
    "wizard.status.warnings": (
        "La configurazione può essere creata, ma controlla gli avvisi."
    ),
    "wizard.status.ready": "La configurazione è pronta.",

    "wizard.advanced_title": "Nuovo tunnel — {name} — modalità avanzata",
})

STRINGS.update({
    "device.window_title": "Aggiungi dispositivo — {tunnel}",
    "device.title": "Aggiungi dispositivo",
    "device.description": (
        "Crea un nuovo peer per il tunnel «{tunnel}». Binary Link Armor "
        "genererà le chiavi e la configurazione QR."
    ),
    "device.name.title": "Nome del dispositivo",
    "device.name.placeholder": "es. client-device",
    "device.name.help": (
        "Binary Link Armor utilizzerà questo nome per identificare il dispositivo."
    ),
    "device.address.title": "Indirizzo VPN del dispositivo",
    "device.address.placeholder": "es. 10.99.0.3/32",
    "device.address.help": (
        "Un indirizzo univoco per questo dispositivo all'interno del tunnel WireGuard."
    ),
    "device.endpoint.title": "Endpoint del server",
    "device.endpoint.placeholder": "es. 192.168.0.150:51820",
    "device.endpoint.help": (
        "L'indirizzo tramite il quale il dispositivo può raggiungere questo tunnel WireGuard."
    ),
    "device.routing.title": "Cosa deve passare attraverso la VPN?",
    "device.routing.remote": "Solo la rete di questo tunnel",
    "device.routing.full": "Tutto il traffico Internet",
    "device.routing.custom": "Impostazioni personalizzate",
    "device.routing.default_help": (
        "L'opzione più sicura per accedere ai dispositivi della rete VPN."
    ),
    "device.routing.remote_help": (
        "Solo il traffico verso la rete indicata passerà attraverso la VPN."
    ),
    "device.routing.full_help": (
        "Tutto il traffico IPv4 e IPv6 del dispositivo verrà instradato attraverso la VPN."
    ),
    "device.routing.custom_help": (
        "Puoi inserire più reti separate da virgole."
    ),
    "device.allowed.title": "Reti disponibili tramite VPN",
    "device.allowed.placeholder": "es. 10.99.0.0/24",
    "device.allowed.help": (
        "Inserisci una o più reti separate da virgole."
    ),
    "device.dns.title": "DNS",
    "device.dns.system": "Non modificare il DNS",
    "device.dns.custom": "DNS personalizzato",
    "device.dns_server.title": "Server DNS",
    "device.dns_server.placeholder": "es. 1.1.1.1",
    "device.dns_server.help": (
        "DNS opzionale utilizzato durante la connessione tramite questo tunnel."
    ),
    "device.keepalive.title": "Mantieni attiva la connessione dietro NAT",
    "device.keepalive.help": (
        "Consigliato per iPhone, iPad, portatili e dispositivi mobili. Valore: 25 s."
    ),
    "device.cancel": "Annulla",
    "device.create": "Crea dispositivo",
    "device.validation.name_missing": "Inserisci un nome per il dispositivo.",
    "device.validation.address_missing": "Inserisci l'indirizzo VPN del dispositivo.",
    "device.validation.address_invalid": "L'indirizzo del dispositivo non è valido.",
    "device.validation.endpoint_missing": "Inserisci l'endpoint del server.",
    "device.validation.endpoint_port": "L'endpoint deve contenere una porta.",
    "device.validation.network_missing": "Inserisci una rete disponibile tramite VPN.",
    "device.validation.dns_missing": "Inserisci l'indirizzo del server DNS.",
    "device.status.ready": "La configurazione del dispositivo è pronta.",

    "global.refreshing": "Aggiornamento…",
    "global.read_error": "Errore di lettura WireGuard",
    "global.active_tunnels.one": "{count} tunnel attivo",
    "global.active_tunnels.other": "{count} tunnel attivi",

    "peer.active_empty": "Il tunnel è attivo, ma non ha restituito alcun peer.",
    "peer.count.one": "{count} peer",
    "peer.count.other": "{count} peer",
    "peer.no_tunnel_selected": "Nessun tunnel selezionato.",
})

STRINGS.update({
    "config_editor.window_title": "Modifica configurazione — {tunnel}",
    "config_editor.title": "Configurazione: {tunnel}",
    "config_editor.description": (
        "Stai modificando direttamente il file di configurazione WireGuard. "
        "Le chiavi private sono visibili in questa finestra."
    ),
    "config_editor.checking": "Verifica della configurazione…",
    "config_editor.validate": "Verifica",
    "config_editor.cancel": "Annulla",
    "config_editor.save": "Salva",

    "config_editor.unsaved": "Modifiche non salvate",
    "config_editor.changed": (
        "La configurazione è stata modificata — esegui la verifica."
    ),
    "config_editor.more": " (+{count} altri)",

    "config_editor.valid_warning": (
        "La configurazione è valida. Avviso: {message}{suffix}"
    ),
    "config_editor.valid": "La configurazione è valida.",

    "config_editor.invalid_title": "Configurazione non valida",
    "config_editor.invalid_body": (
        "La configurazione contiene errori. "
        "Correggili prima di salvare."
    ),

    "config_editor.discard_title": "Modifiche non salvate",
    "config_editor.discard_body": (
        "La configurazione contiene modifiche non salvate.\n\n"
        "Vuoi davvero scartarle?"
    ),
    "config_editor.discard": "Scarta",
    "config_editor.keep_editing": "Annulla",
})

STRINGS.update({
    "qr.window_title": "Configurazione WireGuard",
    "qr.heading": "Scansiona il codice nell’app WireGuard",
    "qr.help": (
        "Su iPad o iPhone, apri WireGuard, seleziona "
        "«Add a Tunnel» → «Create from QR Code» e scansiona il codice."
    ),
    "qr.warning": (
        "Questo codice contiene la chiave privata della configurazione. "
        "Trattala come una password."
    ),
    "qr.done": "Fine",
})

STRINGS.update({
    "peer_card.show_qr": "Mostra QR",
    "peer_card.export": 'Esporta configurazione',
    "peer_card.edit_peer": 'Edit peer',
    "peer_card.copy_public_key": 'Copy PublicKey',
    "peer_card.edit_peer_description": 'Edit the WireGuard parameters for this peer.',
    "peer_card.peer_not_found": "Peer was not found in the tunnel configuration.",
    "peer_card.revoke": 'Revoca accesso',
    "peer_card.revoke_confirm": 'Revocare l’accesso per “{name}”?',
    "peer_card.rename": 'Rinomina',
    "peer_card.rename_prompt": 'Nuovo nome dispositivo:',
    "peer_card.endpoint": "ENDPOINT",
    "peer_card.allowed_ips": "IP CONSENTITI",
    "peer_card.public_key": "CHIAVE PUBBLICA",
    "peer_card.handshake": "HANDSHAKE",

    "peer_card.no_handshake": "Nessun handshake",
    "peer_card.connected": "CONNESSO",
    "peer_card.inactive": "INATTIVO",
    "peer_card.revoked": 'ACCESSO REVOCATO',
    "peer_card.status_no_handshake": "NESSUN HANDSHAKE",
    "peer_card.tunnel_disconnected": 'TUNNEL DISCONNESSO',

    "peer_card.seconds_ago": "{count} s fa",
    "peer_card.minutes_ago": "{count} min fa",
    "peer_card.hours_ago": "{count} h fa",
    "peer_card.days_ago": "{count} g fa",

    "peer_card.rx": "RX",
    "peer_card.tx": "TX",
})

STRINGS.update({
    "editor.no_changes_title": "Nessuna modifica",
    "editor.no_changes_body": "La configurazione non è stata modificata.",

    "editor.active_title": "Tunnel attivo",
    "editor.active_text": "Il tunnel «{tunnel}» è attivo.",
    "editor.active_info": (
        "Il tunnel deve essere riavviato affinché le modifiche "
        "alla configurazione abbiano effetto."
    ),
    "editor.save_only": "Salva senza riavviare",
    "editor.save_restart": "Salva e riavvia",
    "editor.cancel": "Annulla",

    "editor.restart_success_title": "Tunnel riavviato",
    "editor.restart_success_body": (
        "La configurazione è stata salvata e il tunnel riavviato."
    ),
    "editor.previous_backup": (
        "\n\nBackup della configurazione precedente:\n{path}"
    ),

    "editor.restart_failed_title": "Riavvio del tunnel non riuscito",
    "editor.restart_failed_body": (
        "La configurazione è stata salvata, ma non è stato possibile "
        "riavviare il tunnel."
    ),
    "editor.restore_previous": "Ripristina configurazione precedente",
    "editor.close": "Chiudi",

    "editor.restore_failed_title": (
        "Impossibile ripristinare la configurazione"
    ),

    "editor.restored_title": "Configurazione ripristinata",
    "editor.restored_body": (
        "La configurazione precedente è stata ripristinata."
    ),
    "editor.recovery_backup": (
        "\n\nÈ stato creato anche un backup della configurazione appena "
        "annullata:\n{path}"
    ),
    "editor.retry_restart": (
        "\n\nVuoi provare a riavviare nuovamente il tunnel?"
    ),

    "editor.still_down_title": "Il tunnel non è ancora disponibile",
    "editor.still_down_body": (
        "La configurazione precedente è stata ripristinata, ma il "
        "riavvio del tunnel non è ancora riuscito.\n\n{error}"
    ),
    "editor.restored_restarted_body": (
        "La configurazione precedente è stata ripristinata e "
        "il tunnel riavviato."
    ),

    "editor.saved_title": "Configurazione salvata",
    "editor.saved_body": "La configurazione è stata salvata.",
    "editor.backup_created": "\n\nBackup creato:\n{path}",
    "editor.restart_pending": (
        "\n\nIl tunnel utilizza ancora la configurazione precedente. "
        "Le modifiche avranno effetto dopo il riavvio."
    ),
})

STRINGS.update({
    "tunnel.disconnected_status": "○ DISCONNESSO",
    "metric.handshake_title": "Handshake",
    "metric.handshake_description": "Ultima attività dei peer",
    "peer.section_title": "PEERS",
    "peer.connect_button": "Connetti",
    "peer.zero": "0 peer",

    "context.undo": "Annulla",
    "context.redo": "Ripeti",
    "context.cut": "Taglia",
    "context.copy": "Copia",
    "context.paste": "Incolla",
    "context.delete": "Elimina",
    "context.select_all": "Seleziona tutto",
})

STRINGS.update({
    "actions.name_empty": "Il nome del tunnel non può essere vuoto.",
    "actions.name_invalid": (
        "Nome del tunnel non valido.\n\n"
        "Sono consentiti solo lettere, numeri e i seguenti caratteri: _ . -\n"
        "Lunghezza massima: 15 caratteri."
    ),
    "actions.name_exists": "Il tunnel “{name}” esiste già.",

    "actions.created_title": "Tunnel creato",
    "actions.created_body": "Il tunnel “{name}” è stato creato.",

    "actions.device_add_failed_title": "Impossibile aggiungere il dispositivo",

    "actions.delete_title": "Elimina tunnel",
    "actions.delete_active_body": (
        "Non è possibile eliminare un tunnel attivo.\n\n"
        "Disconnettilo prima."
    ),
    "actions.delete_confirm_body": (
        "Vuoi davvero eliminare il tunnel “{tunnel}”?\n\n"
        "Il file di configurazione verrà rimosso da /etc/wireguard."
    ),

    "actions.deleted_title": "Tunnel eliminato",
    "actions.deleted_body": "Il tunnel “{tunnel}” è stato eliminato.",
})

STRINGS.update({
    'validation.tunnel_name': 'Il nome del tunnel può contenere solo lettere, numeri, punti, trattini bassi e trattini e deve essere lungo da 1 a 15 caratteri.',
    'validation.interface_private_key_missing': 'Manca la chiave privata dell’interfaccia.',
    'validation.interface_private_key_invalid': 'La chiave privata non è una chiave WireGuard Base64 valida di 32 byte.',
    'validation.interface_address_missing': 'L’interfaccia non ha un indirizzo IP configurato.',
    'validation.interface_address_invalid': 'Indirizzo dell’interfaccia non valido: {address}',
    'validation.interface_dns_invalid': 'Server DNS non valido: {dns}',
    'validation.interface_listen_port': 'ListenPort deve essere un numero compreso tra 1 e 65535.',
    'validation.interface_mtu': 'MTU deve essere un numero compreso tra 576 e 65535.',
    'validation.peer_public_key_missing': 'Peer {peer}: manca la chiave pubblica.',
    'validation.peer_public_key_invalid': 'Peer {peer}: la chiave pubblica ha un formato non valido.',
    'validation.peer_preshared_key_invalid': 'Peer {peer}: PresharedKey ha un formato non valido.',
    'validation.peer_allowed_missing': 'Peer {peer}: manca AllowedIPs.',
    'validation.peer_allowed_invalid': 'Peer {peer}: AllowedIPs non valido: {value}',
    'validation.peer_endpoint_invalid': 'Peer {peer}: l’endpoint deve avere il formato host:port o [IPv6]:port.',
    'validation.peer_keepalive_invalid': 'Peer {peer}: PersistentKeepalive deve essere un numero compreso tra 0 e 65535.',
    'parser.interface_duplicate': 'La configurazione può contenere una sola sezione [Interface].',
    'parser.interface_before_peer': 'La sezione [Interface] deve apparire prima delle sezioni [Peer].',
    'parser.peer_before_interface': 'Una sezione [Peer] non può apparire prima della sezione [Interface].',
    'parser.unknown_section': 'Sezione sconosciuta [{section}].',
    'parser.option_outside_section': 'L’opzione si trova al di fuori di una sezione.',
    'parser.interface_missing': 'Manca la sezione obbligatoria [Interface].',
    'parser.section_header_invalid': 'Intestazione della sezione non valida.',
    'parser.section_name_empty': 'Il nome della sezione è vuoto.',
    'parser.option_expected': 'Era prevista un’opzione nel formato Chiave = Valore.',
    'parser.option_name_empty': 'Il nome dell’opzione è vuoto.',
    'parser.line_error': 'Riga {line}: {message}',
})

STRINGS.update({
    'backend.invalid_tunnel_name': 'Nome del tunnel non valido.',
    'backend.timeout': 'L’autorizzazione o l’operazione ha superato il tempo limite.',
    'backend.pkexec_missing': 'Il programma pkexec non è stato trovato.',
    'backend.authorization_cancelled': 'L’autorizzazione è stata annullata.',
    'backend.authorization_failed': 'L’autorizzazione non è riuscita.',
    'backend.helper_no_response': 'L’helper non ha restituito alcuna risposta.',
    'backend.helper_invalid_json': 'L’helper ha restituito una risposta non valida.',
    'backend.helper_invalid_format': 'L’helper ha restituito una risposta in un formato non valido.',
    'backend.operation_failed': 'L’operazione non è riuscita.',
    'backend.invalid_tunnel_list': 'L’helper ha restituito un elenco di tunnel non valido.',
    'backend.invalid_snapshot': 'L’helper ha restituito uno snapshot non valido.',
    'backend.config_missing': 'L’helper non ha restituito il contenuto della configurazione.',
    'backend.private_key_generate_failed': 'Impossibile generare la chiave privata WireGuard.',
    'backend.genkey_failed': 'Il comando wg genkey non è riuscito.',
    'backend.genkey_empty': 'wg genkey ha restituito una chiave vuota.',
    'backend.private_key_empty': 'La chiave privata non può essere vuota.',
    'backend.public_key_generate_failed': 'Impossibile derivare la chiave pubblica.',
    'backend.pubkey_failed': 'Il comando wg pubkey non è riuscito.',
    'backend.pubkey_empty': 'wg pubkey ha restituito una chiave vuota.',
    'backend.config_empty': 'La configurazione non può essere vuota.',
    'backend.config_nul': 'La configurazione contiene un carattere NUL non consentito.',
    'backend.invalid_backup_name': 'Nome del file di backup non valido.',
    'client_store.client_exists': 'Il client «{name}» è già salvato.',
    'provisioning.server_private_key_missing': 'La configurazione del server non contiene PrivateKey.',
    'serializer.unsupported_line_type': 'Tipo di riga non supportato: {kind}',
    'error.with_detail': '{message}\n\nDettagli: {detail}',
})
