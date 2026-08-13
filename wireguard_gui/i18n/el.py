STRINGS = {
    "language.name": "Ελληνικά",

    "app.subtitle": "Ασφαλής διαχείριση σηράγγων",
    "app.checking": "Έλεγχος…",
    "global.no_active_tunnels": "○ Δεν υπάρχουν ενεργές σήραγγες",

    "sidebar.tunnels": "ΣΗΡΑΓΓΕΣ",
    "sidebar.add_tunnel": "+ Προσθήκη σήραγγας",
    "sidebar.refresh": "Ανανέωση",

    "tunnel.active": "● ΕΝΕΡΓΗ ΔΙΕΠΑΦΗ",
    "tunnel.active_description": "Η διεπαφή WireGuard είναι ενεργή.",
    "tunnel.disconnected": "○ ΑΠΟΣΥΝΔΕΔΕΜΕΝΟ",
    "tunnel.disconnected_description": "Η σήραγγα είναι αυτή τη στιγμή απενεργοποιημένη.",
    "tunnel.select": "Επιλέξτε σήραγγα",
    "tunnel.select_help": "Επιλέξτε μια σήραγγα από τη λίστα στα αριστερά.",
    "tunnel.connect": "Σύνδεση",
    "tunnel.disconnect": "Αποσύνδεση",
    "tunnel.card_active": "Ενεργή",
    "tunnel.card_disconnected": "Αποσυνδεδεμένη",
    "tunnel.edit": "Επεξεργασία ρύθμισης",
    "tunnel.delete": "Διαγραφή σήραγγας",

    "metric.address_title": "Διεύθυνση",
    "metric.handshake_title": "Handshake",
    "metric.rx_title": "Λήψη",
    "metric.tx_title": "Αποστολή",

    "metric.address": "Διεύθυνση διεπαφής",
    "metric.handshake": "Τελευταία δραστηριότητα peer",
    "metric.rx": "Ληφθέντα δεδομένα",
    "metric.tx": "Απεσταλμένα δεδομένα",

    "peer.heading": "PEERS",
    "peer.add_device": "+ Προσθήκη συσκευής",
    "peer.connect_hint": (
        "Συνδέστε τη σήραγγα για να δείτε πληροφορίες για τα peer."
    ),
}

STRINGS.update({
    "add_tunnel.title": "Προσθήκη σήραγγας",
    "add_tunnel.prompt": "Όνομα νέας σήραγγας:",
    "add_tunnel.ok": "OK",
    "add_tunnel.cancel": "Ακύρωση",

    "wizard.window_title": "Νέα σήραγγα — {name}",
    "wizard.title": "Ρύθμιση νέας σήραγγας",
    "wizard.description": (
        "Εισαγάγετε τις βασικές πληροφορίες. Το Binary Link Armor θα "
        "προετοιμάσει τη διαμόρφωση WireGuard για εσάς."
    ),

    "wizard.interface.title": "Αυτή η συσκευή",
    "wizard.interface.help": (
        "Αυτή είναι η διεύθυνση που θα χρησιμοποιεί η συσκευή μέσα στο VPN. "
        "Συνήθως παρέχεται από τον διαχειριστή VPN ή βρίσκεται στη διαμόρφωση του διακομιστή."
    ),
    "wizard.address.title": "Διεύθυνση VPN αυτής της συσκευής",
    "wizard.address.placeholder": "π.χ. 10.10.0.2/24",
    "wizard.address.help": (
        "Δεν είναι η διεύθυνση του διακομιστή VPN. Είναι η ιδιωτική διεύθυνση "
        "που έχει εκχωρηθεί στη συσκευή μέσα στη σήραγγα."
    ),

    "wizard.dns_mode.title": "Ποιο DNS να χρησιμοποιηθεί;",
    "wizard.dns_mode.system": "Χρήση DNS συστήματος",
    "wizard.dns_mode.custom": "Χρήση προσαρμοσμένου DNS",
    "wizard.dns_mode.system_help": (
        "Η απλούστερη επιλογή. Το σύστημα θα διατηρήσει τις τρέχουσες ρυθμίσεις DNS."
    ),
    "wizard.dns_mode.custom_help": (
        "Η σήραγγα θα χρησιμοποιεί τον διακομιστή DNS που θα ορίσετε."
    ),
    "wizard.dns.title": "Προσαρμοσμένος διακομιστής DNS",
    "wizard.dns.placeholder": "π.χ. 1.1.1.1",
    "wizard.dns.help": (
        "Εισαγάγετε τη διεύθυνση του διακομιστή DNS που θα χρησιμοποιείται όταν η σήραγγα είναι ενεργή."
    ),

    "wizard.peer.title": "Απομακρυσμένη πλευρά",
    "wizard.peer.help": (
        "Αυτός είναι ο διακομιστής WireGuard ή άλλη συσκευή με την οποία θέλετε να συνδεθείτε."
    ),
    "wizard.public_key.title": "Δημόσιο κλειδί διακομιστή / απομακρυσμένης συσκευής",
    "wizard.public_key.placeholder": "επικολλήστε το κλειδί WireGuard 44 χαρακτήρων",
    "wizard.public_key.help": (
        "Χρειάζεστε το δημόσιο κλειδί της συσκευής με την οποία θέλετε να συνδεθείτε. "
        "Συνήθως παρέχεται από τον διαχειριστή VPN ή βρίσκεται στη διαμόρφωση του διακομιστή."
    ),
    "wizard.endpoint.title": "Διεύθυνση διακομιστή",
    "wizard.endpoint.placeholder": "π.χ. vpn.example.com:51820",
    "wizard.endpoint.help": (
        "Εισαγάγετε το όνομα κεντρικού υπολογιστή ή τη διεύθυνση IP του διακομιστή και τη θύρα WireGuard."
    ),

    "wizard.routing.title": "Τι πρέπει να περνά μέσω VPN;",
    "wizard.routing.remote": "Μόνο το επιλεγμένο δίκτυο",
    "wizard.routing.full": "Όλη η κίνηση Internet",
    "wizard.routing.custom": "Προσαρμοσμένες ρυθμίσεις",
    "wizard.routing.remote_help": (
        "Η πιο συνηθισμένη επιλογή. Το Internet λειτουργεί κανονικά και μόνο "
        "η κίνηση προς το επιλεγμένο δίκτυο περνά μέσω VPN."
    ),
    "wizard.routing.full_help": (
        "Όλη η κίνηση IPv4 και IPv6 θα αποστέλλεται μέσω VPN."
    ),
    "wizard.routing.custom_help": "Λειτουργία για προχωρημένους χρήστες.",

    "wizard.allowed.title": "Απομακρυσμένο δίκτυο",
    "wizard.allowed.placeholder": "π.χ. 10.10.0.0/24",
    "wizard.allowed.custom_placeholder": "π.χ. 10.10.0.0/24, 172.16.0.0/16",
    "wizard.allowed.help": (
        "Εισαγάγετε το δίκτυο που είναι διαθέσιμο στην άλλη πλευρά της σήραγγας."
    ),
    "wizard.allowed.custom_help": (
        "Εισαγάγετε ένα ή περισσότερα δίκτυα χωρισμένα με κόμματα."
    ),

    "wizard.keepalive.title": "Διατήρηση σύνδεσης πίσω από δρομολογητή/NAT",
    "wizard.keepalive.help": (
        "Συνιστάται για φορητούς υπολογιστές, οικιακά δίκτυα και κινητές συσκευές. "
        "Το Binary Link Armor θα χρησιμοποιεί τιμή 25 δευτερολέπτων."
    ),

    "wizard.advanced": "Προχωρημένη λειτουργία",
    "wizard.cancel": "Ακύρωση",
    "wizard.create": "Δημιουργία σήραγγας",

    "wizard.validation.public_key": (
        "Το δημόσιο κλειδί πρέπει να είναι έγκυρο κλειδί WireGuard 44 χαρακτήρων."
    ),
    "wizard.validation.endpoint": (
        "Εισαγάγετε διεύθυνση με θύρα, π.χ. vpn.example.com:51820."
    ),
    "wizard.validation.allowed": (
        "Εισαγάγετε έγκυρη διεύθυνση ή δίκτυο, π.χ. 10.10.0.0/24."
    ),
    "wizard.validation.keepalive": "Εισαγάγετε αριθμό δευτερολέπτων από 0 έως 65535.",
    "wizard.validation.public_key_ok": "Το δημόσιο κλειδί φαίνεται έγκυρο.",
    "wizard.validation.endpoint_ok": "Η διεύθυνση του διακομιστή φαίνεται έγκυρη.",
    "wizard.validation.address_missing": (
        "Εισαγάγετε τη διεύθυνση VPN αυτής της συσκευής, π.χ. 10.10.0.2/24."
    ),
    "wizard.validation.endpoint_missing": (
        "Εισαγάγετε τη διεύθυνση και τη θύρα του διακομιστή, π.χ. vpn.example.com:51820."
    ),
    "wizard.validation.network_missing": (
        "Εισαγάγετε δίκτυο προσβάσιμο μέσω VPN, π.χ. 10.10.0.0/24."
    ),
    "wizard.validation.dns_missing": (
        "Εισαγάγετε διεύθυνση διακομιστή DNS, π.χ. 1.1.1.1."
    ),

    "wizard.status.errors": "Συμπληρώστε ή διορθώστε τα επισημασμένα πεδία.",
    "wizard.status.warnings": (
        "Η διαμόρφωση μπορεί να δημιουργηθεί, αλλά ελέγξτε τις προειδοποιήσεις."
    ),
    "wizard.status.ready": "Η διαμόρφωση είναι έτοιμη.",

    "wizard.advanced_title": "Νέα σήραγγα — {name} — προχωρημένη λειτουργία",
})

STRINGS.update({
    "device.window_title": "Προσθήκη συσκευής — {tunnel}",
    "device.title": "Προσθήκη συσκευής",
    "device.description": (
        "Δημιουργήστε ένα νέο peer για τη σήραγγα «{tunnel}». Το Binary Link Armor "
        "θα δημιουργήσει τα κλειδιά και τη διαμόρφωση QR."
    ),
    "device.name.title": "Όνομα συσκευής",
    "device.name.placeholder": "π.χ. client-device",
    "device.name.help": (
        "Το Binary Link Armor θα χρησιμοποιεί αυτό το όνομα για την αναγνώριση της συσκευής."
    ),
    "device.address.title": "Διεύθυνση VPN συσκευής",
    "device.address.placeholder": "π.χ. 10.99.0.3/32",
    "device.address.help": (
        "Μια μοναδική διεύθυνση για αυτή τη συσκευή μέσα στη σήραγγα WireGuard."
    ),
    "device.endpoint.title": "Endpoint διακομιστή",
    "device.endpoint.placeholder": "π.χ. 192.168.0.150:51820",
    "device.endpoint.help": (
        "Η διεύθυνση στην οποία η συσκευή μπορεί να φτάσει αυτή τη σήραγγα WireGuard."
    ),
    "device.routing.title": "Τι πρέπει να περνά μέσω VPN;",
    "device.routing.remote": "Μόνο το δίκτυο αυτής της σήραγγας",
    "device.routing.full": "Όλη η κίνηση Internet",
    "device.routing.custom": "Προσαρμοσμένες ρυθμίσεις",
    "device.routing.default_help": (
        "Η ασφαλέστερη επιλογή για πρόσβαση σε συσκευές του δικτύου VPN."
    ),
    "device.routing.remote_help": (
        "Μόνο η κίνηση προς το καθορισμένο δίκτυο θα περνά μέσω VPN."
    ),
    "device.routing.full_help": (
        "Όλη η κίνηση IPv4 και IPv6 της συσκευής θα δρομολογείται μέσω VPN."
    ),
    "device.routing.custom_help": (
        "Μπορείτε να εισαγάγετε πολλά δίκτυα χωρισμένα με κόμματα."
    ),
    "device.allowed.title": "Δίκτυα διαθέσιμα μέσω VPN",
    "device.allowed.placeholder": "π.χ. 10.99.0.0/24",
    "device.allowed.help": (
        "Εισαγάγετε ένα ή περισσότερα δίκτυα χωρισμένα με κόμματα."
    ),
    "device.dns.title": "DNS",
    "device.dns.system": "Να μην αλλάξει το DNS",
    "device.dns.custom": "Προσαρμοσμένο DNS",
    "device.dns_server.title": "Διακομιστής DNS",
    "device.dns_server.placeholder": "π.χ. 1.1.1.1",
    "device.dns_server.help": (
        "Προαιρετικό DNS που χρησιμοποιείται κατά τη σύνδεση μέσω αυτής της σήραγγας."
    ),
    "device.keepalive.title": "Διατήρηση σύνδεσης πίσω από NAT",
    "device.keepalive.help": (
        "Συνιστάται για iPhone, iPad, φορητούς υπολογιστές και κινητές συσκευές. Τιμή: 25 s."
    ),
    "device.cancel": "Ακύρωση",
    "device.create": "Δημιουργία συσκευής",
    "device.validation.name_missing": "Εισαγάγετε όνομα συσκευής.",
    "device.validation.address_missing": "Εισαγάγετε τη διεύθυνση VPN της συσκευής.",
    "device.validation.address_invalid": "Η διεύθυνση της συσκευής δεν είναι έγκυρη.",
    "device.validation.endpoint_missing": "Εισαγάγετε το endpoint του διακομιστή.",
    "device.validation.endpoint_port": "Το endpoint πρέπει να περιλαμβάνει θύρα.",
    "device.validation.network_missing": "Εισαγάγετε δίκτυο διαθέσιμο μέσω VPN.",
    "device.validation.dns_missing": "Εισαγάγετε τη διεύθυνση του διακομιστή DNS.",
    "device.status.ready": "Η διαμόρφωση της συσκευής είναι έτοιμη.",

    "global.refreshing": "Ανανέωση…",
    "global.read_error": "Σφάλμα ανάγνωσης WireGuard",
    "global.active_tunnels.one": "{count} ενεργή σήραγγα",
    "global.active_tunnels.other": "{count} ενεργές σήραγγες",

    "peer.active_empty": "Η σήραγγα είναι ενεργή, αλλά δεν επέστρεψε peers.",
    "peer.count.one": "{count} peer",
    "peer.count.other": "{count} peers",
    "peer.no_tunnel_selected": "Δεν έχει επιλεγεί σήραγγα.",
})

STRINGS.update({
    "config_editor.window_title": "Επεξεργασία διαμόρφωσης — {tunnel}",
    "config_editor.title": "Διαμόρφωση: {tunnel}",
    "config_editor.description": (
        "Επεξεργάζεστε απευθείας το αρχείο διαμόρφωσης WireGuard. "
        "Τα ιδιωτικά κλειδιά είναι ορατά σε αυτό το παράθυρο."
    ),
    "config_editor.checking": "Έλεγχος διαμόρφωσης…",
    "config_editor.validate": "Έλεγχος",
    "config_editor.cancel": "Ακύρωση",
    "config_editor.save": "Αποθήκευση",

    "config_editor.unsaved": "Μη αποθηκευμένες αλλαγές",
    "config_editor.changed": (
        "Η διαμόρφωση άλλαξε — εκτελέστε τον έλεγχο."
    ),
    "config_editor.more": " (+{count} ακόμη)",

    "config_editor.valid_warning": (
        "Η διαμόρφωση είναι έγκυρη. Προειδοποίηση: {message}{suffix}"
    ),
    "config_editor.valid": "Η διαμόρφωση είναι έγκυρη.",

    "config_editor.invalid_title": "Μη έγκυρη διαμόρφωση",
    "config_editor.invalid_body": (
        "Η διαμόρφωση περιέχει σφάλματα. "
        "Διορθώστε τα πριν από την αποθήκευση."
    ),

    "config_editor.discard_title": "Μη αποθηκευμένες αλλαγές",
    "config_editor.discard_body": (
        "Η διαμόρφωση περιέχει μη αποθηκευμένες αλλαγές.\n\n"
        "Είστε βέβαιοι ότι θέλετε να τις απορρίψετε;"
    ),
    "config_editor.discard": "Απόρριψη",
    "config_editor.keep_editing": "Ακύρωση",
})

STRINGS.update({
    "qr.window_title": "Διαμόρφωση WireGuard",
    "qr.heading": "Σαρώστε τον κωδικό στην εφαρμογή WireGuard",
    "qr.help": (
        "Σε iPad ή iPhone, ανοίξτε το WireGuard, επιλέξτε "
        "«Add a Tunnel» → «Create from QR Code» και σαρώστε τον κωδικό."
    ),
    "qr.warning": (
        "Αυτός ο κωδικός περιέχει το ιδιωτικό κλειδί της διαμόρφωσης. "
        "Αντιμετωπίστε τον σαν κωδικό πρόσβασης."
    ),
    "qr.done": "Τέλος",
})

STRINGS.update({
    "peer_card.show_qr": "Εμφάνιση QR",
    "peer_card.export": 'Εξαγωγή διαμόρφωσης',
    "peer_card.edit_peer": 'Edit peer',
    "peer_card.copy_public_key": 'Copy PublicKey',
    "peer_card.edit_peer_description": 'Edit the WireGuard parameters for this peer.',
    "peer_card.peer_not_found": "Peer was not found in the tunnel configuration.",
    "peer_card.revoke": 'Ανάκληση πρόσβασης',
    "peer_card.revoke_confirm": 'Ανάκληση πρόσβασης για «{name}»;',
    "peer_card.rename": 'Μετονομασία',
    "peer_card.rename_prompt": 'Νέο όνομα συσκευής:',
    "peer_card.endpoint": "ΤΕΛΙΚΟ ΣΗΜΕΙΟ",
    "peer_card.allowed_ips": "ΕΠΙΤΡΕΠΟΜΕΝΕΣ IP",
    "peer_card.public_key": "ΔΗΜΟΣΙΟ ΚΛΕΙΔΙ",
    "peer_card.handshake": "HANDSHAKE",

    "peer_card.no_handshake": "Χωρίς handshake",
    "peer_card.connected": "ΣΥΝΔΕΔΕΜΕΝΟ",
    "peer_card.inactive": "ΑΝΕΝΕΡΓΟ",
    "peer_card.revoked": 'Η ΠΡΟΣΒΑΣΗ ΑΝΑΚΛΗΘΗΚΕ',
    "peer_card.status_no_handshake": "ΧΩΡΙΣ HANDSHAKE",
    "peer_card.tunnel_disconnected": 'Η ΣΗΡΑΓΓΑ ΑΠΟΣΥΝΔΕΘΗΚΕ',

    "peer_card.seconds_ago": "πριν από {count} δ.",
    "peer_card.minutes_ago": "πριν από {count} λεπ.",
    "peer_card.hours_ago": "πριν από {count} ώ.",
    "peer_card.days_ago": "πριν από {count} ημ.",

    "peer_card.rx": "RX",
    "peer_card.tx": "TX",
})

STRINGS.update({
    "editor.no_changes_title": "Καμία αλλαγή",
    "editor.no_changes_body": "Η διαμόρφωση δεν έχει αλλάξει.",

    "editor.active_title": "Ενεργό τούνελ",
    "editor.active_text": "Το τούνελ «{tunnel}» είναι ενεργό.",
    "editor.active_info": (
        "Το τούνελ πρέπει να επανεκκινηθεί ώστε οι αλλαγές "
        "της διαμόρφωσης να τεθούν σε ισχύ."
    ),
    "editor.save_only": "Αποθήκευση χωρίς επανεκκίνηση",
    "editor.save_restart": "Αποθήκευση και επανεκκίνηση",
    "editor.cancel": "Ακύρωση",

    "editor.restart_success_title": "Το τούνελ επανεκκινήθηκε",
    "editor.restart_success_body": (
        "Η διαμόρφωση αποθηκεύτηκε και το τούνελ επανεκκινήθηκε."
    ),
    "editor.previous_backup": (
        "\n\nΑντίγραφο ασφαλείας της προηγούμενης διαμόρφωσης:\n{path}"
    ),

    "editor.restart_failed_title": "Η επανεκκίνηση του τούνελ απέτυχε",
    "editor.restart_failed_body": (
        "Η διαμόρφωση αποθηκεύτηκε, αλλά το τούνελ δεν μπόρεσε "
        "να επανεκκινηθεί."
    ),
    "editor.restore_previous": "Επαναφορά προηγούμενης διαμόρφωσης",
    "editor.close": "Κλείσιμο",

    "editor.restore_failed_title": "Δεν ήταν δυνατή η επαναφορά της διαμόρφωσης",

    "editor.restored_title": "Η διαμόρφωση επαναφέρθηκε",
    "editor.restored_body": "Η προηγούμενη διαμόρφωση επαναφέρθηκε.",
    "editor.recovery_backup": (
        "\n\nΔημιουργήθηκε επίσης αντίγραφο ασφαλείας της διαμόρφωσης "
        "που μόλις αναιρέθηκε:\n{path}"
    ),
    "editor.retry_restart": (
        "\n\nΘέλετε να δοκιμάσετε ξανά την επανεκκίνηση του τούνελ;"
    ),

    "editor.still_down_title": "Το τούνελ παραμένει μη διαθέσιμο",
    "editor.still_down_body": (
        "Η προηγούμενη διαμόρφωση επαναφέρθηκε, αλλά η επανεκκίνηση "
        "του τούνελ εξακολουθεί να αποτυγχάνει.\n\n{error}"
    ),
    "editor.restored_restarted_body": (
        "Η προηγούμενη διαμόρφωση επαναφέρθηκε και το τούνελ επανεκκινήθηκε."
    ),

    "editor.saved_title": "Η διαμόρφωση αποθηκεύτηκε",
    "editor.saved_body": "Η διαμόρφωση αποθηκεύτηκε.",
    "editor.backup_created": "\n\nΔημιουργήθηκε αντίγραφο ασφαλείας:\n{path}",
    "editor.restart_pending": (
        "\n\nΤο τούνελ εξακολουθεί να χρησιμοποιεί την προηγούμενη "
        "διαμόρφωση. Οι αλλαγές θα ισχύσουν μετά την επανεκκίνηση."
    ),
})

STRINGS.update({
    "tunnel.disconnected_status": "○ ΑΠΟΣΥΝΔΕΔΕΜΕΝΟ",
    "metric.handshake_title": "Handshake",
    "metric.handshake_description": "Τελευταία δραστηριότητα peer",
    "peer.section_title": "PEERS",
    "peer.connect_button": "Σύνδεση",
    "peer.zero": "0 peers",

    "context.undo": "Αναίρεση",
    "context.redo": "Επανάληψη",
    "context.cut": "Αποκοπή",
    "context.copy": "Αντιγραφή",
    "context.paste": "Επικόλληση",
    "context.delete": "Διαγραφή",
    "context.select_all": "Επιλογή όλων",
})

STRINGS.update({
    "actions.name_empty": "Το όνομα του τούνελ δεν μπορεί να είναι κενό.",
    "actions.name_invalid": (
        "Μη έγκυρο όνομα τούνελ.\n\n"
        "Επιτρέπονται μόνο γράμματα, αριθμοί και οι ακόλουθοι χαρακτήρες: _ . -\n"
        "Μέγιστο μήκος: 15 χαρακτήρες."
    ),
    "actions.name_exists": "Το τούνελ «{name}» υπάρχει ήδη.",

    "actions.created_title": "Το τούνελ δημιουργήθηκε",
    "actions.created_body": "Το τούνελ «{name}» δημιουργήθηκε.",

    "actions.device_add_failed_title": "Δεν ήταν δυνατή η προσθήκη της συσκευής",

    "actions.delete_title": "Διαγραφή τούνελ",
    "actions.delete_active_body": (
        "Ένα ενεργό τούνελ δεν μπορεί να διαγραφεί.\n\n"
        "Αποσυνδέστε το πρώτα."
    ),
    "actions.delete_confirm_body": (
        "Είστε βέβαιοι ότι θέλετε να διαγράψετε το τούνελ «{tunnel}»;\n\n"
        "Το αρχείο διαμόρφωσης θα αφαιρεθεί από το /etc/wireguard."
    ),

    "actions.deleted_title": "Το τούνελ διαγράφηκε",
    "actions.deleted_body": "Το τούνελ «{tunnel}» διαγράφηκε.",
})

STRINGS.update({
    'validation.tunnel_name': 'Το όνομα του τούνελ μπορεί να περιέχει μόνο γράμματα, αριθμούς, τελείες, κάτω παύλες και παύλες και πρέπει να έχει μήκος από 1 έως 15 χαρακτήρες.',
    'validation.interface_private_key_missing': 'Λείπει το ιδιωτικό κλειδί της διεπαφής.',
    'validation.interface_private_key_invalid': 'Το ιδιωτικό κλειδί δεν είναι έγκυρο κλειδί WireGuard Base64 32 byte.',
    'validation.interface_address_missing': 'Η διεπαφή δεν έχει διαμορφωμένη διεύθυνση IP.',
    'validation.interface_address_invalid': 'Μη έγκυρη διεύθυνση διεπαφής: {address}',
    'validation.interface_dns_invalid': 'Μη έγκυρος διακομιστής DNS: {dns}',
    'validation.interface_listen_port': 'Το ListenPort πρέπει να είναι αριθμός από 1 έως 65535.',
    'validation.interface_mtu': 'Το MTU πρέπει να είναι αριθμός από 576 έως 65535.',
    'validation.peer_public_key_missing': 'Peer {peer}: λείπει το δημόσιο κλειδί.',
    'validation.peer_public_key_invalid': 'Peer {peer}: το δημόσιο κλειδί έχει μη έγκυρη μορφή.',
    'validation.peer_preshared_key_invalid': 'Peer {peer}: το PresharedKey έχει μη έγκυρη μορφή.',
    'validation.peer_allowed_missing': 'Peer {peer}: λείπει το AllowedIPs.',
    'validation.peer_allowed_invalid': 'Peer {peer}: μη έγκυρο AllowedIPs: {value}',
    'validation.peer_endpoint_invalid': 'Peer {peer}: το endpoint πρέπει να έχει μορφή host:port ή [IPv6]:port.',
    'validation.peer_keepalive_invalid': 'Peer {peer}: το PersistentKeepalive πρέπει να είναι αριθμός από 0 έως 65535.',
    'parser.interface_duplicate': 'Η διαμόρφωση μπορεί να περιέχει μόνο μία ενότητα [Interface].',
    'parser.interface_before_peer': 'Η ενότητα [Interface] πρέπει να εμφανίζεται πριν από τις ενότητες [Peer].',
    'parser.peer_before_interface': 'Μια ενότητα [Peer] δεν μπορεί να εμφανίζεται πριν από την ενότητα [Interface].',
    'parser.unknown_section': 'Άγνωστη ενότητα [{section}].',
    'parser.option_outside_section': 'Η επιλογή βρίσκεται εκτός ενότητας.',
    'parser.interface_missing': 'Λείπει η απαιτούμενη ενότητα [Interface].',
    'parser.section_header_invalid': 'Μη έγκυρη κεφαλίδα ενότητας.',
    'parser.section_name_empty': 'Το όνομα της ενότητας είναι κενό.',
    'parser.option_expected': 'Αναμενόταν επιλογή στη μορφή Κλειδί = Τιμή.',
    'parser.option_name_empty': 'Το όνομα της επιλογής είναι κενό.',
    'parser.line_error': 'Γραμμή {line}: {message}',
})

STRINGS.update({
    'backend.invalid_tunnel_name': 'Μη έγκυρο όνομα τούνελ.',
    'backend.timeout': 'Η εξουσιοδότηση ή η λειτουργία έληξε λόγω χρονικού ορίου.',
    'backend.pkexec_missing': 'Το πρόγραμμα pkexec δεν βρέθηκε.',
    'backend.authorization_cancelled': 'Η εξουσιοδότηση ακυρώθηκε.',
    'backend.authorization_failed': 'Η εξουσιοδότηση απέτυχε.',
    'backend.helper_no_response': 'Το βοηθητικό πρόγραμμα δεν επέστρεψε απάντηση.',
    'backend.helper_invalid_json': 'Το βοηθητικό πρόγραμμα επέστρεψε μη έγκυρη απάντηση.',
    'backend.helper_invalid_format': 'Το βοηθητικό πρόγραμμα επέστρεψε απάντηση σε μη έγκυρη μορφή.',
    'backend.operation_failed': 'Η λειτουργία απέτυχε.',
    'backend.invalid_tunnel_list': 'Το βοηθητικό πρόγραμμα επέστρεψε μη έγκυρη λίστα τούνελ.',
    'backend.invalid_snapshot': 'Το βοηθητικό πρόγραμμα επέστρεψε μη έγκυρο snapshot.',
    'backend.config_missing': 'Το βοηθητικό πρόγραμμα δεν επέστρεψε περιεχόμενο διαμόρφωσης.',
    'backend.private_key_generate_failed': 'Δεν ήταν δυνατή η δημιουργία του ιδιωτικού κλειδιού WireGuard.',
    'backend.genkey_failed': 'Η εντολή wg genkey απέτυχε.',
    'backend.genkey_empty': 'Το wg genkey επέστρεψε κενό κλειδί.',
    'backend.private_key_empty': 'Το ιδιωτικό κλειδί δεν μπορεί να είναι κενό.',
    'backend.public_key_generate_failed': 'Δεν ήταν δυνατή η παραγωγή του δημόσιου κλειδιού.',
    'backend.pubkey_failed': 'Η εντολή wg pubkey απέτυχε.',
    'backend.pubkey_empty': 'Το wg pubkey επέστρεψε κενό κλειδί.',
    'backend.config_empty': 'Η διαμόρφωση δεν μπορεί να είναι κενή.',
    'backend.config_nul': 'Η διαμόρφωση περιέχει απαγορευμένο χαρακτήρα NUL.',
    'backend.invalid_backup_name': 'Μη έγκυρο όνομα αρχείου αντιγράφου ασφαλείας.',
    'client_store.client_exists': 'Ο πελάτης «{name}» είναι ήδη αποθηκευμένος.',
    'provisioning.server_private_key_missing': 'Η διαμόρφωση του διακομιστή δεν περιέχει PrivateKey.',
    'serializer.unsupported_line_type': 'Μη υποστηριζόμενος τύπος γραμμής: {kind}',
    'error.with_detail': '{message}\n\nΛεπτομέρειες: {detail}',
})
