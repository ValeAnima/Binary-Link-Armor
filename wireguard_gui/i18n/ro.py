STRINGS = {
    "language.name": "Română",

    "app.subtitle": "Control securizat al tunelurilor",
    "app.checking": "Se verifică…",
    "global.no_active_tunnels": "○ Niciun tunel activ",

    "sidebar.tunnels": "TUNELURI",
    "sidebar.add_tunnel": "+ Adaugă tunel",
    "sidebar.refresh": "Reîmprospătează",

    "tunnel.active": "● INTERFAȚĂ ACTIVĂ",
    "tunnel.active_description": "Interfața WireGuard este activă.",
    "tunnel.disconnected": "○ DECONECTAT",
    "tunnel.disconnected_description": "Tunelul este momentan dezactivat.",
    "tunnel.select": "Selectează un tunel",
    "tunnel.select_help": "Selectează un tunel din lista din stânga.",
    "tunnel.connect": "Conectează",
    "tunnel.disconnect": "Deconectează",
    "tunnel.card_active": "Activ",
    "tunnel.card_disconnected": "Deconectat",
    "tunnel.edit": "Editează configurația",
    "tunnel.delete": "Șterge tunelul",

    "metric.address_title": "Adresă",
    "metric.handshake_title": "Handshake",
    "metric.rx_title": "Primit",
    "metric.tx_title": "Trimis",

    "metric.address": "Adresa interfeței",
    "metric.handshake": "Ultima activitate a peerilor",
    "metric.rx": "Date primite",
    "metric.tx": "Date trimise",

    "peer.heading": "PEERS",
    "peer.add_device": "+ Adaugă dispozitiv",
    "peer.connect_hint": (
        "Conectează tunelul pentru a vedea informațiile despre peeri."
    ),
}

STRINGS.update({
    "add_tunnel.title": "Adaugă tunel",
    "add_tunnel.prompt": "Numele noului tunel:",
    "add_tunnel.ok": "OK",
    "add_tunnel.cancel": "Anulează",

    "wizard.window_title": "Tunel nou — {name}",
    "wizard.title": "Configurează un tunel nou",
    "wizard.description": (
        "Introduceți informațiile de bază. Binary Link Armor va pregăti "
        "configurația WireGuard pentru dvs."
    ),

    "wizard.interface.title": "Acest dispozitiv",
    "wizard.interface.help": (
        "Aceasta este adresa pe care dispozitivul o va utiliza în VPN. "
        "De obicei este furnizată de administratorul VPN sau se găsește "
        "în configurația serverului."
    ),
    "wizard.address.title": "Adresa VPN a acestui dispozitiv",
    "wizard.address.placeholder": "de ex. 10.10.0.2/24",
    "wizard.address.help": (
        "Aceasta nu este adresa serverului VPN. Este adresa privată atribuită "
        "acestui dispozitiv în interiorul tunelului."
    ),

    "wizard.dns_mode.title": "Ce DNS trebuie utilizat?",
    "wizard.dns_mode.system": "Folosește DNS-ul sistemului",
    "wizard.dns_mode.custom": "Folosește DNS personalizat",
    "wizard.dns_mode.system_help": (
        "Cea mai simplă opțiune. Sistemul își va păstra setările DNS actuale."
    ),
    "wizard.dns_mode.custom_help": (
        "Tunelul va utiliza serverul DNS specificat."
    ),
    "wizard.dns.title": "Server DNS personalizat",
    "wizard.dns.placeholder": "de ex. 1.1.1.1",
    "wizard.dns.help": (
        "Introduceți adresa serverului DNS utilizat cât timp tunelul este activ."
    ),

    "wizard.peer.title": "Partea la distanță",
    "wizard.peer.help": (
        "Acesta este serverul WireGuard sau alt dispozitiv cu care doriți "
        "să stabiliți conexiunea."
    ),
    "wizard.public_key.title": "Cheia publică a serverului / dispozitivului la distanță",
    "wizard.public_key.placeholder": "lipiți cheia WireGuard de 44 de caractere",
    "wizard.public_key.help": (
        "Aveți nevoie de cheia publică a dispozitivului la care doriți să vă conectați. "
        "De obicei este furnizată de administratorul VPN sau se găsește în configurația serverului."
    ),
    "wizard.endpoint.title": "Adresa serverului",
    "wizard.endpoint.placeholder": "de ex. vpn.example.com:51820",
    "wizard.endpoint.help": (
        "Introduceți numele gazdei sau adresa IP a serverului și portul WireGuard."
    ),

    "wizard.routing.title": "Ce trebuie să treacă prin VPN?",
    "wizard.routing.remote": "Doar rețeaua selectată",
    "wizard.routing.full": "Tot traficul de Internet",
    "wizard.routing.custom": "Setări personalizate",
    "wizard.routing.remote_help": (
        "Cea mai frecventă opțiune. Internetul funcționează normal și doar traficul "
        "către rețeaua selectată trece prin VPN."
    ),
    "wizard.routing.full_help": (
        "Tot traficul IPv4 și IPv6 va fi trimis prin VPN."
    ),
    "wizard.routing.custom_help": "Mod pentru utilizatori avansați.",

    "wizard.allowed.title": "Rețea la distanță",
    "wizard.allowed.placeholder": "de ex. 10.10.0.0/24",
    "wizard.allowed.custom_placeholder": "de ex. 10.10.0.0/24, 172.16.0.0/16",
    "wizard.allowed.help": (
        "Introduceți rețeaua disponibilă la celălalt capăt al tunelului."
    ),
    "wizard.allowed.custom_help": (
        "Introduceți una sau mai multe rețele separate prin virgule."
    ),

    "wizard.keepalive.title": "Menține conexiunea activă în spatele unui router/NAT",
    "wizard.keepalive.help": (
        "Recomandat pentru laptopuri, rețele de acasă și dispozitive mobile. "
        "Binary Link Armor va utiliza valoarea de 25 de secunde."
    ),

    "wizard.advanced": "Mod avansat",
    "wizard.cancel": "Anulează",
    "wizard.create": "Creează tunel",

    "wizard.validation.public_key": (
        "Cheia publică trebuie să fie o cheie WireGuard validă de 44 de caractere."
    ),
    "wizard.validation.endpoint": (
        "Introduceți o adresă cu port, de ex. vpn.example.com:51820."
    ),
    "wizard.validation.allowed": (
        "Introduceți o adresă sau o rețea validă, de ex. 10.10.0.0/24."
    ),
    "wizard.validation.keepalive": "Introduceți un număr de secunde între 0 și 65535.",
    "wizard.validation.public_key_ok": "Cheia publică pare validă.",
    "wizard.validation.endpoint_ok": "Adresa serverului pare validă.",
    "wizard.validation.address_missing": (
        "Introduceți adresa VPN a acestui dispozitiv, de ex. 10.10.0.2/24."
    ),
    "wizard.validation.endpoint_missing": (
        "Introduceți adresa și portul serverului, de ex. vpn.example.com:51820."
    ),
    "wizard.validation.network_missing": (
        "Introduceți o rețea accesibilă prin VPN, de ex. 10.10.0.0/24."
    ),
    "wizard.validation.dns_missing": (
        "Introduceți adresa unui server DNS, de ex. 1.1.1.1."
    ),

    "wizard.status.errors": "Completați sau corectați câmpurile evidențiate.",
    "wizard.status.warnings": (
        "Configurația poate fi creată, dar verificați avertismentele."
    ),
    "wizard.status.ready": "Configurația este gata.",

    "wizard.advanced_title": "Tunel nou — {name} — mod avansat",
})

STRINGS.update({
    "device.window_title": "Adaugă dispozitiv — {tunnel}",
    "device.title": "Adaugă dispozitiv",
    "device.description": (
        "Creați un peer nou pentru tunelul „{tunnel}”. Binary Link Armor "
        "va genera cheile și configurația QR."
    ),
    "device.name.title": "Numele dispozitivului",
    "device.name.placeholder": "de ex. client-device",
    "device.name.help": (
        "Binary Link Armor va utiliza acest nume pentru identificarea dispozitivului."
    ),
    "device.address.title": "Adresa VPN a dispozitivului",
    "device.address.placeholder": "de ex. 10.99.0.3/32",
    "device.address.help": (
        "O adresă unică pentru acest dispozitiv în tunelul WireGuard."
    ),
    "device.endpoint.title": "Endpoint server",
    "device.endpoint.placeholder": "de ex. 192.168.0.150:51820",
    "device.endpoint.help": (
        "Adresa la care dispozitivul poate găsi acest tunel WireGuard."
    ),
    "device.routing.title": "Ce trebuie să treacă prin VPN?",
    "device.routing.remote": "Doar rețeaua acestui tunel",
    "device.routing.full": "Tot traficul de Internet",
    "device.routing.custom": "Setări personalizate",
    "device.routing.default_help": (
        "Cea mai sigură opțiune pentru accesarea dispozitivelor din rețeaua VPN."
    ),
    "device.routing.remote_help": (
        "Doar traficul către rețeaua specificată va trece prin VPN."
    ),
    "device.routing.full_help": (
        "Tot traficul IPv4 și IPv6 al dispozitivului va fi direcționat prin VPN."
    ),
    "device.routing.custom_help": (
        "Puteți introduce mai multe rețele separate prin virgule."
    ),
    "device.allowed.title": "Rețele disponibile prin VPN",
    "device.allowed.placeholder": "de ex. 10.99.0.0/24",
    "device.allowed.help": (
        "Introduceți una sau mai multe rețele separate prin virgule."
    ),
    "device.dns.title": "DNS",
    "device.dns.system": "Nu modifica DNS",
    "device.dns.custom": "DNS personalizat",
    "device.dns_server.title": "Server DNS",
    "device.dns_server.placeholder": "de ex. 1.1.1.1",
    "device.dns_server.help": (
        "DNS opțional utilizat în timpul conexiunii prin acest tunel."
    ),
    "device.keepalive.title": "Menține conexiunea activă în spatele NAT",
    "device.keepalive.help": (
        "Recomandat pentru iPhone, iPad, laptopuri și dispozitive mobile. Valoare: 25 s."
    ),
    "device.cancel": "Anulează",
    "device.create": "Creează dispozitiv",
    "device.validation.name_missing": "Introduceți numele dispozitivului.",
    "device.validation.address_missing": "Introduceți adresa VPN a dispozitivului.",
    "device.validation.address_invalid": "Adresa dispozitivului este invalidă.",
    "device.validation.endpoint_missing": "Introduceți endpointul serverului.",
    "device.validation.endpoint_port": "Endpointul trebuie să conțină un port.",
    "device.validation.network_missing": "Introduceți o rețea disponibilă prin VPN.",
    "device.validation.dns_missing": "Introduceți adresa serverului DNS.",
    "device.status.ready": "Configurația dispozitivului este gata.",

    "global.refreshing": "Se actualizează…",
    "global.read_error": "Eroare la citirea WireGuard",
    "global.active_tunnels.one": "{count} tunel activ",
    "global.active_tunnels.other": "{count} tuneluri active",

    "peer.active_empty": "Tunelul este activ, dar nu a returnat niciun peer.",
    "peer.count.one": "{count} peer",
    "peer.count.other": "{count} peeri",
    "peer.no_tunnel_selected": "Nu este selectat niciun tunel.",
})

STRINGS.update({
    "config_editor.window_title": "Editează configurația — {tunnel}",
    "config_editor.title": "Configurație: {tunnel}",
    "config_editor.description": (
        "Editați direct fișierul de configurare WireGuard. "
        "Cheile private sunt vizibile în această fereastră."
    ),
    "config_editor.checking": "Se verifică configurația…",
    "config_editor.validate": "Verifică",
    "config_editor.cancel": "Anulează",
    "config_editor.save": "Salvează",

    "config_editor.unsaved": "Modificări nesalvate",
    "config_editor.changed": (
        "Configurația a fost modificată — executați verificarea."
    ),
    "config_editor.more": " (+încă {count})",

    "config_editor.valid_warning": (
        "Configurația este validă. Avertisment: {message}{suffix}"
    ),
    "config_editor.valid": "Configurația este validă.",

    "config_editor.invalid_title": "Configurație invalidă",
    "config_editor.invalid_body": (
        "Configurația conține erori. "
        "Corectați-le înainte de salvare."
    ),

    "config_editor.discard_title": "Modificări nesalvate",
    "config_editor.discard_body": (
        "Configurația conține modificări nesalvate.\n\n"
        "Sigur doriți să le eliminați?"
    ),
    "config_editor.discard": "Elimină",
    "config_editor.keep_editing": "Anulează",
})

STRINGS.update({
    "qr.window_title": "Configurație WireGuard",
    "qr.heading": "Scanați codul în aplicația WireGuard",
    "qr.help": (
        "Pe iPad sau iPhone, deschideți WireGuard, selectați "
        "„Add a Tunnel” → „Create from QR Code”, apoi scanați codul."
    ),
    "qr.warning": (
        "Acest cod conține cheia privată a configurației. "
        "Tratați-o ca pe o parolă."
    ),
    "qr.done": "Gata",
})

STRINGS.update({
    "peer_card.show_qr": "Afișează QR",
    "peer_card.export": 'Exportă configurația',
    "peer_card.edit_peer": 'Edit peer',
    "peer_card.copy_public_key": 'Copy PublicKey',
    "peer_card.edit_peer_description": 'Edit the WireGuard parameters for this peer.',
    "peer_card.peer_not_found": "Peer was not found in the tunnel configuration.",
    "peer_card.revoke": 'Revocă accesul',
    "peer_card.revoke_confirm": 'Revocați accesul pentru „{name}”?',
    "peer_card.rename": 'Redenumește',
    "peer_card.rename_prompt": 'Noul nume al dispozitivului:',
    "peer_card.endpoint": "ENDPOINT",
    "peer_card.allowed_ips": "IP-URI PERMISE",
    "peer_card.public_key": "CHEIE PUBLICĂ",
    "peer_card.handshake": "HANDSHAKE",

    "peer_card.no_handshake": "Fără handshake",
    "peer_card.connected": "CONECTAT",
    "peer_card.inactive": "INACTIV",
    "peer_card.revoked": 'ACCES REVOCAT',
    "peer_card.status_no_handshake": "FĂRĂ HANDSHAKE",
    "peer_card.tunnel_disconnected": 'TUNEL DECONECTAT',

    "peer_card.seconds_ago": "acum {count} s",
    "peer_card.minutes_ago": "acum {count} min",
    "peer_card.hours_ago": "acum {count} h",
    "peer_card.days_ago": "acum {count} zile",

    "peer_card.rx": "RX",
    "peer_card.tx": "TX",
})

STRINGS.update({
    "editor.no_changes_title": "Nicio modificare",
    "editor.no_changes_body": "Configurația nu a fost modificată.",

    "editor.active_title": "Tunel activ",
    "editor.active_text": "Tunelul „{tunnel}” este activ.",
    "editor.active_info": (
        "Tunelul trebuie repornit pentru ca modificările configurației "
        "să intre în vigoare."
    ),
    "editor.save_only": "Salvează fără repornire",
    "editor.save_restart": "Salvează și repornește",
    "editor.cancel": "Anulează",

    "editor.restart_success_title": "Tunel repornit",
    "editor.restart_success_body": (
        "Configurația a fost salvată și tunelul a fost repornit."
    ),
    "editor.previous_backup": (
        "\n\nCopie de siguranță a configurației anterioare:\n{path}"
    ),

    "editor.restart_failed_title": "Repornirea tunelului a eșuat",
    "editor.restart_failed_body": (
        "Configurația a fost salvată, dar tunelul nu a putut fi repornit."
    ),
    "editor.restore_previous": "Restaurează configurația anterioară",
    "editor.close": "Închide",

    "editor.restore_failed_title": "Configurația nu a putut fi restaurată",

    "editor.restored_title": "Configurație restaurată",
    "editor.restored_body": "Configurația anterioară a fost restaurată.",
    "editor.recovery_backup": (
        "\n\nConfigurația care tocmai a fost anulată a fost și ea "
        "salvată ca copie de siguranță:\n{path}"
    ),
    "editor.retry_restart": (
        "\n\nDoriți să încercați din nou repornirea tunelului?"
    ),

    "editor.still_down_title": "Tunelul este în continuare indisponibil",
    "editor.still_down_body": (
        "Configurația anterioară a fost restaurată, dar repornirea "
        "tunelului a eșuat din nou.\n\n{error}"
    ),
    "editor.restored_restarted_body": (
        "Configurația anterioară a fost restaurată și tunelul repornit."
    ),

    "editor.saved_title": "Configurație salvată",
    "editor.saved_body": "Configurația a fost salvată.",
    "editor.backup_created": "\n\nCopie de siguranță creată:\n{path}",
    "editor.restart_pending": (
        "\n\nTunelul rulează în continuare cu configurația anterioară. "
        "Modificările vor intra în vigoare după repornire."
    ),
})

STRINGS.update({
    "tunnel.disconnected_status": "○ DECONECTAT",
    "metric.handshake_title": "Handshake",
    "metric.handshake_description": "Ultima activitate a peerului",
    "peer.section_title": "PEERS",
    "peer.connect_button": "Conectează",
    "peer.zero": "0 peers",

    "context.undo": "Anulează",
    "context.redo": "Refă",
    "context.cut": "Decupează",
    "context.copy": "Copiază",
    "context.paste": "Lipește",
    "context.delete": "Șterge",
    "context.select_all": "Selectează tot",
})

STRINGS.update({
    "actions.name_empty": "Numele tunelului nu poate fi gol.",
    "actions.name_invalid": (
        "Nume de tunel nevalid.\n\n"
        "Sunt permise doar litere, cifre și următoarele caractere: _ . -\n"
        "Lungime maximă: 15 caractere."
    ),
    "actions.name_exists": "Tunelul „{name}” există deja.",

    "actions.created_title": "Tunel creat",
    "actions.created_body": "Tunelul „{name}” a fost creat.",

    "actions.device_add_failed_title": "Dispozitivul nu a putut fi adăugat",

    "actions.delete_title": "Șterge tunelul",
    "actions.delete_active_body": (
        "Un tunel activ nu poate fi șters.\n\n"
        "Deconectați-l mai întâi."
    ),
    "actions.delete_confirm_body": (
        "Sigur doriți să ștergeți tunelul „{tunnel}”?\n\n"
        "Fișierul de configurare va fi eliminat din /etc/wireguard."
    ),

    "actions.deleted_title": "Tunel șters",
    "actions.deleted_body": "Tunelul „{tunnel}” a fost șters.",
})

STRINGS.update({
    'validation.tunnel_name': 'Numele tunelului poate conține numai litere, cifre, puncte, caractere de subliniere și cratime și trebuie să aibă între 1 și 15 caractere.',
    'validation.interface_private_key_missing': 'Lipsește cheia privată a interfeței.',
    'validation.interface_private_key_invalid': 'Cheia privată nu este o cheie WireGuard Base64 validă de 32 de octeți.',
    'validation.interface_address_missing': 'Interfața nu are configurată nicio adresă IP.',
    'validation.interface_address_invalid': 'Adresă de interfață nevalidă: {address}',
    'validation.interface_dns_invalid': 'Server DNS nevalid: {dns}',
    'validation.interface_listen_port': 'ListenPort trebuie să fie un număr între 1 și 65535.',
    'validation.interface_mtu': 'MTU trebuie să fie un număr între 576 și 65535.',
    'validation.peer_public_key_missing': 'Peer {peer}: lipsește cheia publică.',
    'validation.peer_public_key_invalid': 'Peer {peer}: cheia publică are un format nevalid.',
    'validation.peer_preshared_key_invalid': 'Peer {peer}: PresharedKey are un format nevalid.',
    'validation.peer_allowed_missing': 'Peer {peer}: lipsește AllowedIPs.',
    'validation.peer_allowed_invalid': 'Peer {peer}: AllowedIPs nevalid: {value}',
    'validation.peer_endpoint_invalid': 'Peer {peer}: endpoint-ul trebuie să aibă formatul host:port sau [IPv6]:port.',
    'validation.peer_keepalive_invalid': 'Peer {peer}: PersistentKeepalive trebuie să fie un număr între 0 și 65535.',
    'parser.interface_duplicate': 'Configurația poate conține o singură secțiune [Interface].',
    'parser.interface_before_peer': 'Secțiunea [Interface] trebuie să apară înaintea secțiunilor [Peer].',
    'parser.peer_before_interface': 'O secțiune [Peer] nu poate apărea înaintea secțiunii [Interface].',
    'parser.unknown_section': 'Secțiune necunoscută [{section}].',
    'parser.option_outside_section': 'Opțiunea se află în afara unei secțiuni.',
    'parser.interface_missing': 'Lipsește secțiunea obligatorie [Interface].',
    'parser.section_header_invalid': 'Antet de secțiune nevalid.',
    'parser.section_name_empty': 'Numele secțiunii este gol.',
    'parser.option_expected': 'Era așteptată o opțiune în formatul Cheie = Valoare.',
    'parser.option_name_empty': 'Numele opțiunii este gol.',
    'parser.line_error': 'Linia {line}: {message}',
})

STRINGS.update({
    'backend.invalid_tunnel_name': 'Nume de tunel nevalid.',
    'backend.timeout': 'Autorizarea sau operația a depășit timpul limită.',
    'backend.pkexec_missing': 'Programul pkexec nu a fost găsit.',
    'backend.authorization_cancelled': 'Autorizarea a fost anulată.',
    'backend.authorization_failed': 'Autorizarea a eșuat.',
    'backend.helper_no_response': 'Programul auxiliar nu a returnat niciun răspuns.',
    'backend.helper_invalid_json': 'Programul auxiliar a returnat un răspuns nevalid.',
    'backend.helper_invalid_format': 'Programul auxiliar a returnat un răspuns într-un format nevalid.',
    'backend.operation_failed': 'Operația a eșuat.',
    'backend.invalid_tunnel_list': 'Programul auxiliar a returnat o listă de tuneluri nevalidă.',
    'backend.invalid_snapshot': 'Programul auxiliar a returnat un snapshot nevalid.',
    'backend.config_missing': 'Programul auxiliar nu a returnat conținutul configurației.',
    'backend.private_key_generate_failed': 'Nu s-a putut genera cheia privată WireGuard.',
    'backend.genkey_failed': 'Comanda wg genkey a eșuat.',
    'backend.genkey_empty': 'wg genkey a returnat o cheie goală.',
    'backend.private_key_empty': 'Cheia privată nu poate fi goală.',
    'backend.public_key_generate_failed': 'Nu s-a putut deriva cheia publică.',
    'backend.pubkey_failed': 'Comanda wg pubkey a eșuat.',
    'backend.pubkey_empty': 'wg pubkey a returnat o cheie goală.',
    'backend.config_empty': 'Configurația nu poate fi goală.',
    'backend.config_nul': 'Configurația conține un caracter NUL interzis.',
    'backend.invalid_backup_name': 'Nume nevalid pentru fișierul de backup.',
    'client_store.client_exists': 'Clientul „{name}” este deja salvat.',
    'provisioning.server_private_key_missing': 'Configurația serverului nu conține PrivateKey.',
    'serializer.unsupported_line_type': 'Tip de linie neacceptat: {kind}',
    'error.with_detail': '{message}\n\nDetalii: {detail}',
})
