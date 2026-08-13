STRINGS = {
    "language.name": "Français",

    "app.subtitle": "Gestion sécurisée des tunnels",
    "app.checking": "Vérification…",
    "global.no_active_tunnels": "○ Aucun tunnel actif",

    "sidebar.tunnels": "TUNNELS",
    "sidebar.add_tunnel": "+ Ajouter un tunnel",
    "sidebar.refresh": "Actualiser",

    "tunnel.active": "● INTERFACE ACTIVE",
    "tunnel.active_description": "L’interface WireGuard est active.",
    "tunnel.disconnected": "○ DÉCONNECTÉ",
    "tunnel.disconnected_description": "Le tunnel est actuellement désactivé.",
    "tunnel.select": "Sélectionner un tunnel",
    "tunnel.select_help": "Sélectionnez un tunnel dans la liste à gauche.",
    "tunnel.connect": "Connecter",
    "tunnel.disconnect": "Déconnecter",
    "tunnel.card_active": "Actif",
    "tunnel.card_disconnected": "Déconnecté",
    "tunnel.edit": "Modifier la configuration",
    "tunnel.delete": "Supprimer le tunnel",

    "metric.address_title": "Adresse",
    "metric.handshake_title": "Handshake",
    "metric.rx_title": "Reçu",
    "metric.tx_title": "Envoyé",

    "metric.address": "Adresse de l’interface",
    "metric.handshake": "Dernière activité des peers",
    "metric.rx": "Données reçues",
    "metric.tx": "Données envoyées",

    "peer.heading": "PEERS",
    "peer.add_device": "+ Ajouter un appareil",
    "peer.connect_hint": (
        "Connectez le tunnel pour afficher les informations des peers."
    ),
}

STRINGS.update({
    "add_tunnel.title": "Ajouter un tunnel",
    "add_tunnel.prompt": "Nom du nouveau tunnel :",
    "add_tunnel.ok": "OK",
    "add_tunnel.cancel": "Annuler",

    "wizard.window_title": "Nouveau tunnel — {name}",
    "wizard.title": "Configurer un nouveau tunnel",
    "wizard.description": (
        "Saisissez les informations de base. Binary Link Armor préparera "
        "la configuration WireGuard pour vous."
    ),

    "wizard.interface.title": "Cet appareil",
    "wizard.interface.help": (
        "Il s'agit de l'adresse utilisée par cet appareil dans le VPN. "
        "Elle est généralement fournie par l'administrateur VPN ou se trouve "
        "dans la configuration du serveur."
    ),
    "wizard.address.title": "Adresse VPN de cet appareil",
    "wizard.address.placeholder": "p. ex. 10.10.0.2/24",
    "wizard.address.help": (
        "Il ne s'agit pas de l'adresse du serveur VPN. C'est l'adresse privée "
        "attribuée à cet appareil dans le tunnel."
    ),

    "wizard.dns_mode.title": "Quel DNS utiliser ?",
    "wizard.dns_mode.system": "Utiliser le DNS système",
    "wizard.dns_mode.custom": "Utiliser un DNS personnalisé",
    "wizard.dns_mode.system_help": (
        "L'option la plus simple. Le système conservera ses paramètres DNS actuels."
    ),
    "wizard.dns_mode.custom_help": (
        "Le tunnel utilisera le serveur DNS que vous indiquez."
    ),
    "wizard.dns.title": "Serveur DNS personnalisé",
    "wizard.dns.placeholder": "p. ex. 1.1.1.1",
    "wizard.dns.help": (
        "Saisissez l'adresse du serveur DNS à utiliser lorsque le tunnel est actif."
    ),

    "wizard.peer.title": "Extrémité distante",
    "wizard.peer.help": (
        "Il s'agit du serveur WireGuard ou d'un autre appareil avec lequel "
        "vous souhaitez établir la connexion."
    ),
    "wizard.public_key.title": "Clé publique du serveur / appareil distant",
    "wizard.public_key.placeholder": "collez la clé WireGuard de 44 caractères",
    "wizard.public_key.help": (
        "Vous avez besoin de la clé publique de l'appareil auquel vous souhaitez "
        "vous connecter. Elle est généralement fournie par l'administrateur VPN "
        "ou se trouve dans la configuration du serveur."
    ),
    "wizard.endpoint.title": "Adresse du serveur",
    "wizard.endpoint.placeholder": "p. ex. vpn.example.com:51820",
    "wizard.endpoint.help": (
        "Saisissez le nom d'hôte ou l'adresse IP du serveur ainsi que le port WireGuard."
    ),

    "wizard.routing.title": "Que doit acheminer le VPN ?",
    "wizard.routing.remote": "Uniquement le réseau sélectionné",
    "wizard.routing.full": "Tout le trafic Internet",
    "wizard.routing.custom": "Paramètres personnalisés",
    "wizard.routing.remote_help": (
        "L'option la plus courante. Internet fonctionne normalement et seul "
        "le trafic vers le réseau sélectionné passe par le VPN."
    ),
    "wizard.routing.full_help": (
        "Tout le trafic IPv4 et IPv6 sera acheminé par le VPN."
    ),
    "wizard.routing.custom_help": "Mode destiné aux utilisateurs avancés.",

    "wizard.allowed.title": "Réseau distant",
    "wizard.allowed.placeholder": "p. ex. 10.10.0.0/24",
    "wizard.allowed.custom_placeholder": "p. ex. 10.10.0.0/24, 172.16.0.0/16",
    "wizard.allowed.help": (
        "Saisissez le réseau accessible de l'autre côté du tunnel."
    ),
    "wizard.allowed.custom_help": (
        "Saisissez un ou plusieurs réseaux séparés par des virgules."
    ),

    "wizard.keepalive.title": "Maintenir la connexion derrière un routeur/NAT",
    "wizard.keepalive.help": (
        "Recommandé pour les ordinateurs portables, les réseaux domestiques "
        "et les appareils mobiles. Binary Link Armor utilisera 25 secondes."
    ),

    "wizard.advanced": "Mode avancé",
    "wizard.cancel": "Annuler",
    "wizard.create": "Créer le tunnel",

    "wizard.validation.public_key": (
        "La clé publique doit être une clé WireGuard valide de 44 caractères."
    ),
    "wizard.validation.endpoint": (
        "Saisissez une adresse avec un port, p. ex. vpn.example.com:51820."
    ),
    "wizard.validation.allowed": (
        "Saisissez une adresse ou un réseau valide, p. ex. 10.10.0.0/24."
    ),
    "wizard.validation.keepalive": "Saisissez un nombre de secondes entre 0 et 65535.",
    "wizard.validation.public_key_ok": "La clé publique semble valide.",
    "wizard.validation.endpoint_ok": "L'adresse du serveur semble valide.",
    "wizard.validation.address_missing": (
        "Saisissez l'adresse VPN de cet appareil, p. ex. 10.10.0.2/24."
    ),
    "wizard.validation.endpoint_missing": (
        "Saisissez l'adresse et le port du serveur, p. ex. vpn.example.com:51820."
    ),
    "wizard.validation.network_missing": (
        "Saisissez un réseau accessible via le VPN, p. ex. 10.10.0.0/24."
    ),
    "wizard.validation.dns_missing": "Saisissez une adresse de serveur DNS, p. ex. 1.1.1.1.",

    "wizard.status.errors": "Complétez ou corrigez les champs indiqués.",
    "wizard.status.warnings": (
        "La configuration peut être créée, mais vérifiez les avertissements."
    ),
    "wizard.status.ready": "La configuration est prête.",

    "wizard.advanced_title": "Nouveau tunnel — {name} — mode avancé",
})

STRINGS.update({
    "device.window_title": "Ajouter un appareil — {tunnel}",
    "device.title": "Ajouter un appareil",
    "device.description": (
        "Créez un nouveau pair pour le tunnel « {tunnel} ». Binary Link Armor "
        "générera les clés et la configuration QR."
    ),
    "device.name.title": "Nom de l'appareil",
    "device.name.placeholder": "p. ex. client-device",
    "device.name.help": (
        "Ce nom sera utilisé par Binary Link Armor pour identifier l'appareil."
    ),
    "device.address.title": "Adresse VPN de l'appareil",
    "device.address.placeholder": "p. ex. 10.99.0.3/32",
    "device.address.help": (
        "Une adresse unique pour cet appareil dans le tunnel WireGuard."
    ),
    "device.endpoint.title": "Point de terminaison du serveur",
    "device.endpoint.placeholder": "p. ex. 192.168.0.150:51820",
    "device.endpoint.help": (
        "L'adresse à laquelle l'appareil peut joindre ce tunnel WireGuard."
    ),
    "device.routing.title": "Que doit acheminer le VPN ?",
    "device.routing.remote": "Uniquement le réseau de ce tunnel",
    "device.routing.full": "Tout le trafic Internet",
    "device.routing.custom": "Paramètres personnalisés",
    "device.routing.default_help": (
        "L'option la plus sûre pour accéder aux appareils du réseau VPN."
    ),
    "device.routing.remote_help": (
        "Seul le trafic vers le réseau indiqué passera par le VPN."
    ),
    "device.routing.full_help": (
        "Tout le trafic IPv4 et IPv6 de l'appareil sera acheminé par le VPN."
    ),
    "device.routing.custom_help": (
        "Vous pouvez saisir plusieurs réseaux séparés par des virgules."
    ),
    "device.allowed.title": "Réseaux accessibles via le VPN",
    "device.allowed.placeholder": "p. ex. 10.99.0.0/24",
    "device.allowed.help": (
        "Saisissez un ou plusieurs réseaux séparés par des virgules."
    ),
    "device.dns.title": "DNS",
    "device.dns.system": "Ne pas modifier le DNS",
    "device.dns.custom": "DNS personnalisé",
    "device.dns_server.title": "Serveur DNS",
    "device.dns_server.placeholder": "p. ex. 1.1.1.1",
    "device.dns_server.help": (
        "DNS facultatif utilisé lors de la connexion via ce tunnel."
    ),
    "device.keepalive.title": "Maintenir la connexion derrière le NAT",
    "device.keepalive.help": (
        "Recommandé pour iPhone, iPad, ordinateurs portables et appareils mobiles. Valeur : 25 s."
    ),
    "device.cancel": "Annuler",
    "device.create": "Créer l'appareil",
    "device.validation.name_missing": "Saisissez un nom d'appareil.",
    "device.validation.address_missing": "Saisissez l'adresse VPN de l'appareil.",
    "device.validation.address_invalid": "L'adresse de l'appareil est incorrecte.",
    "device.validation.endpoint_missing": "Saisissez le point de terminaison du serveur.",
    "device.validation.endpoint_port": "Le point de terminaison doit contenir un port.",
    "device.validation.network_missing": "Saisissez un réseau accessible via le VPN.",
    "device.validation.dns_missing": "Saisissez l'adresse du serveur DNS.",
    "device.status.ready": "La configuration de l'appareil est prête.",

    "global.refreshing": "Actualisation…",
    "global.read_error": "Erreur de lecture WireGuard",
    "global.active_tunnels.one": "{count} tunnel actif",
    "global.active_tunnels.other": "{count} tunnels actifs",

    "peer.active_empty": "Le tunnel est actif, mais aucun pair n'a été renvoyé.",
    "peer.count.one": "{count} pair",
    "peer.count.other": "{count} pairs",
    "peer.no_tunnel_selected": "Aucun tunnel sélectionné.",
})

STRINGS.update({
    "config_editor.window_title": "Modifier la configuration — {tunnel}",
    "config_editor.title": "Configuration : {tunnel}",
    "config_editor.description": (
        "Vous modifiez directement le fichier de configuration WireGuard. "
        "Les clés privées sont visibles dans cette fenêtre."
    ),
    "config_editor.checking": "Vérification de la configuration…",
    "config_editor.validate": "Vérifier",
    "config_editor.cancel": "Annuler",
    "config_editor.save": "Enregistrer",

    "config_editor.unsaved": "Modifications non enregistrées",
    "config_editor.changed": (
        "La configuration a été modifiée — lancez la vérification."
    ),
    "config_editor.more": " (+{count} autres)",

    "config_editor.valid_warning": (
        "La configuration est valide. Avertissement : {message}{suffix}"
    ),
    "config_editor.valid": "La configuration est valide.",

    "config_editor.invalid_title": "Configuration non valide",
    "config_editor.invalid_body": (
        "La configuration contient des erreurs. "
        "Corrigez-les avant d'enregistrer."
    ),

    "config_editor.discard_title": "Modifications non enregistrées",
    "config_editor.discard_body": (
        "La configuration contient des modifications non enregistrées.\n\n"
        "Voulez-vous vraiment les abandonner ?"
    ),
    "config_editor.discard": "Abandonner",
    "config_editor.keep_editing": "Annuler",
})

STRINGS.update({
    "qr.window_title": "Configuration WireGuard",
    "qr.heading": "Scannez le code dans l’application WireGuard",
    "qr.help": (
        "Sur votre iPad ou iPhone, ouvrez WireGuard, choisissez "
        "« Add a Tunnel » → « Create from QR Code », puis scannez le code."
    ),
    "qr.warning": (
        "Ce code contient la clé privée de la configuration. "
        "Traitez-la comme un mot de passe."
    ),
    "qr.done": "Terminé",
})

STRINGS.update({
    "peer_card.show_qr": "Afficher le QR",
    "peer_card.export": 'Exporter la configuration',
    "peer_card.edit_peer": 'Edit peer',
    "peer_card.copy_public_key": 'Copy PublicKey',
    "peer_card.edit_peer_description": 'Edit the WireGuard parameters for this peer.',
    "peer_card.peer_not_found": "Peer was not found in the tunnel configuration.",
    "peer_card.revoke": 'Révoquer l’accès',
    "peer_card.revoke_confirm": 'Révoquer l’accès de « {name} » ?',
    "peer_card.rename": 'Renommer',
    "peer_card.rename_prompt": 'Nouveau nom de l’appareil :',
    "peer_card.endpoint": "POINT DE TERMINAISON",
    "peer_card.allowed_ips": "IP AUTORISÉES",
    "peer_card.public_key": "CLÉ PUBLIQUE",
    "peer_card.handshake": "HANDSHAKE",

    "peer_card.no_handshake": "Aucun handshake",
    "peer_card.connected": "CONNECTÉ",
    "peer_card.inactive": "INACTIF",
    "peer_card.revoked": 'ACCÈS RÉVOQUÉ',
    "peer_card.status_no_handshake": "AUCUN HANDSHAKE",
    "peer_card.tunnel_disconnected": 'TUNNEL DÉCONNECTÉ',

    "peer_card.seconds_ago": "il y a {count} s",
    "peer_card.minutes_ago": "il y a {count} min",
    "peer_card.hours_ago": "il y a {count} h",
    "peer_card.days_ago": "il y a {count} j",

    "peer_card.rx": "RX",
    "peer_card.tx": "TX",
})

STRINGS.update({
    "editor.no_changes_title": "Aucune modification",
    "editor.no_changes_body": "La configuration n’a pas été modifiée.",

    "editor.active_title": "Tunnel actif",
    "editor.active_text": "Le tunnel « {tunnel} » est actif.",
    "editor.active_info": (
        "Le tunnel doit être redémarré pour que les modifications "
        "de configuration prennent effet."
    ),
    "editor.save_only": "Enregistrer sans redémarrer",
    "editor.save_restart": "Enregistrer et redémarrer",
    "editor.cancel": "Annuler",

    "editor.restart_success_title": "Tunnel redémarré",
    "editor.restart_success_body": (
        "La configuration a été enregistrée et le tunnel redémarré."
    ),
    "editor.previous_backup": (
        "\n\nSauvegarde de la configuration précédente :\n{path}"
    ),

    "editor.restart_failed_title": "Échec du redémarrage du tunnel",
    "editor.restart_failed_body": (
        "La configuration a été enregistrée, mais le tunnel "
        "n’a pas pu être redémarré."
    ),
    "editor.restore_previous": "Restaurer la configuration précédente",
    "editor.close": "Fermer",

    "editor.restore_failed_title": (
        "Impossible de restaurer la configuration"
    ),

    "editor.restored_title": "Configuration restaurée",
    "editor.restored_body": (
        "La configuration précédente a été restaurée."
    ),
    "editor.recovery_backup": (
        "\n\nLa configuration qui vient d’être annulée a également "
        "été sauvegardée :\n{path}"
    ),
    "editor.retry_restart": (
        "\n\nVoulez-vous essayer de redémarrer le tunnel à nouveau ?"
    ),

    "editor.still_down_title": "Le tunnel reste indisponible",
    "editor.still_down_body": (
        "La configuration précédente a été restaurée, mais le redémarrage "
        "du tunnel a encore échoué.\n\n{error}"
    ),
    "editor.restored_restarted_body": (
        "La configuration précédente a été restaurée et le tunnel redémarré."
    ),

    "editor.saved_title": "Configuration enregistrée",
    "editor.saved_body": "La configuration a été enregistrée.",
    "editor.backup_created": "\n\nSauvegarde créée :\n{path}",
    "editor.restart_pending": (
        "\n\nLe tunnel utilise toujours la configuration précédente. "
        "Les modifications prendront effet après son redémarrage."
    ),
})

STRINGS.update({
    "tunnel.disconnected_status": "○ DÉCONNECTÉ",
    "metric.handshake_title": "Handshake",
    "metric.handshake_description": "Dernière activité des peers",
    "peer.section_title": "PEERS",
    "peer.connect_button": "Connecter",
    "peer.zero": "0 peer",

    "context.undo": "Annuler",
    "context.redo": "Rétablir",
    "context.cut": "Couper",
    "context.copy": "Copier",
    "context.paste": "Coller",
    "context.delete": "Supprimer",
    "context.select_all": "Tout sélectionner",
})

STRINGS.update({
    "actions.name_empty": "Le nom du tunnel ne peut pas être vide.",
    "actions.name_invalid": (
        "Nom de tunnel non valide.\n\n"
        "Seuls les lettres, les chiffres et les caractères suivants sont autorisés : _ . -\n"
        "Longueur maximale : 15 caractères."
    ),
    "actions.name_exists": "Le tunnel « {name} » existe déjà.",

    "actions.created_title": "Tunnel créé",
    "actions.created_body": "Le tunnel « {name} » a été créé.",

    "actions.device_add_failed_title": "Impossible d’ajouter l’appareil",

    "actions.delete_title": "Supprimer le tunnel",
    "actions.delete_active_body": (
        "Un tunnel actif ne peut pas être supprimé.\n\n"
        "Déconnectez-le d’abord."
    ),
    "actions.delete_confirm_body": (
        "Voulez-vous vraiment supprimer le tunnel « {tunnel} » ?\n\n"
        "Le fichier de configuration sera supprimé de /etc/wireguard."
    ),

    "actions.deleted_title": "Tunnel supprimé",
    "actions.deleted_body": "Le tunnel « {tunnel} » a été supprimé.",
})

STRINGS.update({
    'validation.tunnel_name': 'Le nom du tunnel ne peut contenir que des lettres, des chiffres, des points, des traits de soulignement et des tirets, et doit comporter de 1 à 15 caractères.',
    'validation.interface_private_key_missing': 'La clé privée de l’interface est manquante.',
    'validation.interface_private_key_invalid': 'La clé privée n’est pas une clé WireGuard Base64 valide de 32 octets.',
    'validation.interface_address_missing': 'Aucune adresse IP n’est configurée pour l’interface.',
    'validation.interface_address_invalid': 'Adresse d’interface non valide : {address}',
    'validation.interface_dns_invalid': 'Serveur DNS non valide : {dns}',
    'validation.interface_listen_port': 'ListenPort doit être un nombre compris entre 1 et 65535.',
    'validation.interface_mtu': 'MTU doit être un nombre compris entre 576 et 65535.',
    'validation.peer_public_key_missing': 'Peer {peer} : la clé publique est manquante.',
    'validation.peer_public_key_invalid': 'Peer {peer} : le format de la clé publique n’est pas valide.',
    'validation.peer_preshared_key_invalid': 'Peer {peer} : le format de PresharedKey n’est pas valide.',
    'validation.peer_allowed_missing': 'Peer {peer} : AllowedIPs est manquant.',
    'validation.peer_allowed_invalid': 'Peer {peer} : AllowedIPs non valide : {value}',
    'validation.peer_endpoint_invalid': 'Peer {peer} : l’endpoint doit utiliser le format host:port ou [IPv6]:port.',
    'validation.peer_keepalive_invalid': 'Peer {peer} : PersistentKeepalive doit être un nombre compris entre 0 et 65535.',
    'parser.interface_duplicate': 'La configuration ne peut contenir qu’une seule section [Interface].',
    'parser.interface_before_peer': 'La section [Interface] doit apparaître avant les sections [Peer].',
    'parser.peer_before_interface': 'Une section [Peer] ne peut pas apparaître avant la section [Interface].',
    'parser.unknown_section': 'Section inconnue [{section}].',
    'parser.option_outside_section': 'L’option se trouve en dehors d’une section.',
    'parser.interface_missing': 'La section [Interface] requise est manquante.',
    'parser.section_header_invalid': 'En-tête de section non valide.',
    'parser.section_name_empty': 'Le nom de la section est vide.',
    'parser.option_expected': 'Une option au format Clé = Valeur était attendue.',
    'parser.option_name_empty': 'Le nom de l’option est vide.',
    'parser.line_error': 'Ligne {line} : {message}',
})

STRINGS.update({
    'backend.invalid_tunnel_name': 'Nom de tunnel non valide.',
    'backend.timeout': 'L’autorisation ou l’opération a expiré.',
    'backend.pkexec_missing': 'Le programme pkexec est introuvable.',
    'backend.authorization_cancelled': 'L’autorisation a été annulée.',
    'backend.authorization_failed': 'L’autorisation a échoué.',
    'backend.helper_no_response': 'L’utilitaire n’a renvoyé aucune réponse.',
    'backend.helper_invalid_json': 'L’utilitaire a renvoyé une réponse non valide.',
    'backend.helper_invalid_format': 'L’utilitaire a renvoyé une réponse dans un format non valide.',
    'backend.operation_failed': 'L’opération a échoué.',
    'backend.invalid_tunnel_list': 'L’utilitaire a renvoyé une liste de tunnels non valide.',
    'backend.invalid_snapshot': 'L’utilitaire a renvoyé un instantané non valide.',
    'backend.config_missing': 'L’utilitaire n’a renvoyé aucun contenu de configuration.',
    'backend.private_key_generate_failed': 'Impossible de générer la clé privée WireGuard.',
    'backend.genkey_failed': 'La commande wg genkey a échoué.',
    'backend.genkey_empty': 'wg genkey a renvoyé une clé vide.',
    'backend.private_key_empty': 'La clé privée ne peut pas être vide.',
    'backend.public_key_generate_failed': 'Impossible de dériver la clé publique.',
    'backend.pubkey_failed': 'La commande wg pubkey a échoué.',
    'backend.pubkey_empty': 'wg pubkey a renvoyé une clé vide.',
    'backend.config_empty': 'La configuration ne peut pas être vide.',
    'backend.config_nul': 'La configuration contient un caractère NUL interdit.',
    'backend.invalid_backup_name': 'Nom de fichier de sauvegarde non valide.',
    'client_store.client_exists': 'Le client « {name} » est déjà enregistré.',
    'provisioning.server_private_key_missing': 'La configuration du serveur ne contient pas PrivateKey.',
    'serializer.unsupported_line_type': 'Type de ligne non pris en charge : {kind}',
    'error.with_detail': '{message}\n\nDétails : {detail}',
})
