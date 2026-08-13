STRINGS = {
    "language.name": "Español",

    "app.subtitle": "Control seguro de túneles",
    "app.checking": "Comprobando…",
    "global.no_active_tunnels": "○ No hay túneles activos",

    "sidebar.tunnels": "TÚNELES",
    "sidebar.add_tunnel": "+ Añadir túnel",
    "sidebar.refresh": "Actualizar",

    "tunnel.active": "● INTERFAZ ACTIVA",
    "tunnel.active_description": "La interfaz WireGuard está activa.",
    "tunnel.disconnected": "○ DESCONECTADO",
    "tunnel.disconnected_description": "El túnel está desactivado actualmente.",
    "tunnel.select": "Seleccionar túnel",
    "tunnel.select_help": "Selecciona un túnel de la lista de la izquierda.",
    "tunnel.connect": "Conectar",
    "tunnel.disconnect": "Desconectar",
    "tunnel.card_active": "Activo",
    "tunnel.card_disconnected": "Desconectado",
    "tunnel.edit": "Editar configuración",
    "tunnel.delete": "Eliminar túnel",

    "metric.address_title": "Dirección",
    "metric.handshake_title": "Handshake",
    "metric.rx_title": "Recibido",
    "metric.tx_title": "Enviado",

    "metric.address": "Dirección de la interfaz",
    "metric.handshake": "Última actividad de peers",
    "metric.rx": "Datos recibidos",
    "metric.tx": "Datos enviados",

    "peer.heading": "PEERS",
    "peer.add_device": "+ Añadir dispositivo",
    "peer.connect_hint": (
        "Conecta el túnel para ver la información de los peers."
    ),
}

STRINGS.update({
    "add_tunnel.title": "Añadir túnel",
    "add_tunnel.prompt": "Nombre del nuevo túnel:",
    "add_tunnel.ok": "OK",
    "add_tunnel.cancel": "Cancelar",

    "wizard.window_title": "Nuevo túnel — {name}",
    "wizard.title": "Configurar un nuevo túnel",
    "wizard.description": (
        "Introduce la información básica. Binary Link Armor preparará "
        "la configuración de WireGuard por ti."
    ),

    "wizard.interface.title": "Este dispositivo",
    "wizard.interface.help": (
        "Esta es la dirección que utilizará este dispositivo dentro de la VPN. "
        "Normalmente la proporciona el administrador de la VPN o aparece en "
        "la configuración del servidor."
    ),
    "wizard.address.title": "Dirección VPN de este dispositivo",
    "wizard.address.placeholder": "p. ej. 10.10.0.2/24",
    "wizard.address.help": (
        "No es la dirección del servidor VPN. Es la dirección privada asignada "
        "a este dispositivo dentro del túnel."
    ),

    "wizard.dns_mode.title": "¿Qué DNS debe utilizarse?",
    "wizard.dns_mode.system": "Usar DNS del sistema",
    "wizard.dns_mode.custom": "Usar DNS personalizado",
    "wizard.dns_mode.system_help": (
        "La opción más sencilla. El sistema mantendrá su configuración DNS actual."
    ),
    "wizard.dns_mode.custom_help": (
        "El túnel utilizará el servidor DNS que indiques."
    ),
    "wizard.dns.title": "Servidor DNS personalizado",
    "wizard.dns.placeholder": "p. ej. 1.1.1.1",
    "wizard.dns.help": (
        "Introduce la dirección del servidor DNS que se utilizará mientras "
        "el túnel esté activo."
    ),

    "wizard.peer.title": "Extremo remoto",
    "wizard.peer.help": (
        "Es el servidor WireGuard u otro dispositivo con el que deseas "
        "establecer la conexión."
    ),
    "wizard.public_key.title": "Clave pública del servidor / dispositivo remoto",
    "wizard.public_key.placeholder": "pega la clave WireGuard de 44 caracteres",
    "wizard.public_key.help": (
        "Necesitas la clave pública del dispositivo al que deseas conectarte. "
        "Normalmente la proporciona el administrador de la VPN o se encuentra "
        "en la configuración del servidor."
    ),
    "wizard.endpoint.title": "Dirección del servidor",
    "wizard.endpoint.placeholder": "p. ej. vpn.example.com:51820",
    "wizard.endpoint.help": (
        "Introduce el nombre de host o la dirección IP del servidor y el puerto "
        "de WireGuard."
    ),

    "wizard.routing.title": "¿Qué debe pasar por la VPN?",
    "wizard.routing.remote": "Solo la red seleccionada",
    "wizard.routing.full": "Todo el tráfico de Internet",
    "wizard.routing.custom": "Configuración personalizada",
    "wizard.routing.remote_help": (
        "La opción más habitual. Internet funciona normalmente y solo el tráfico "
        "hacia la red seleccionada pasa por la VPN."
    ),
    "wizard.routing.full_help": (
        "Todo el tráfico IPv4 e IPv6 se enviará a través de la VPN."
    ),
    "wizard.routing.custom_help": "Modo para usuarios avanzados.",

    "wizard.allowed.title": "Red remota",
    "wizard.allowed.placeholder": "p. ej. 10.10.0.0/24",
    "wizard.allowed.custom_placeholder": "p. ej. 10.10.0.0/24, 172.16.0.0/16",
    "wizard.allowed.help": (
        "Introduce la red disponible en el otro extremo del túnel."
    ),
    "wizard.allowed.custom_help": (
        "Introduce una o varias redes separadas por comas."
    ),

    "wizard.keepalive.title": "Mantener la conexión detrás de un router/NAT",
    "wizard.keepalive.help": (
        "Recomendado para portátiles, redes domésticas y dispositivos móviles. "
        "Binary Link Armor utilizará un valor de 25 segundos."
    ),

    "wizard.advanced": "Modo avanzado",
    "wizard.cancel": "Cancelar",
    "wizard.create": "Crear túnel",

    "wizard.validation.public_key": (
        "La clave pública debe ser una clave WireGuard válida de 44 caracteres."
    ),
    "wizard.validation.endpoint": (
        "Introduce una dirección con puerto, p. ej. vpn.example.com:51820."
    ),
    "wizard.validation.allowed": (
        "Introduce una dirección o red válida, p. ej. 10.10.0.0/24."
    ),
    "wizard.validation.keepalive": "Introduce un número de segundos entre 0 y 65535.",
    "wizard.validation.public_key_ok": "La clave pública parece válida.",
    "wizard.validation.endpoint_ok": "La dirección del servidor parece válida.",
    "wizard.validation.address_missing": (
        "Introduce la dirección VPN de este dispositivo, p. ej. 10.10.0.2/24."
    ),
    "wizard.validation.endpoint_missing": (
        "Introduce la dirección y el puerto del servidor, p. ej. vpn.example.com:51820."
    ),
    "wizard.validation.network_missing": (
        "Introduce una red accesible mediante la VPN, p. ej. 10.10.0.0/24."
    ),
    "wizard.validation.dns_missing": (
        "Introduce una dirección de servidor DNS, p. ej. 1.1.1.1."
    ),

    "wizard.status.errors": "Completa o corrige los campos marcados.",
    "wizard.status.warnings": (
        "La configuración puede crearse, pero revisa las advertencias."
    ),
    "wizard.status.ready": "La configuración está lista.",

    "wizard.advanced_title": "Nuevo túnel — {name} — modo avanzado",
})

STRINGS.update({
    "device.window_title": "Añadir dispositivo — {tunnel}",
    "device.title": "Añadir dispositivo",
    "device.description": (
        "Crea un nuevo peer para el túnel «{tunnel}». Binary Link Armor "
        "generará las claves y la configuración QR."
    ),
    "device.name.title": "Nombre del dispositivo",
    "device.name.placeholder": "p. ej. client-device",
    "device.name.help": (
        "Binary Link Armor utilizará este nombre para identificar el dispositivo."
    ),
    "device.address.title": "Dirección VPN del dispositivo",
    "device.address.placeholder": "p. ej. 10.99.0.3/32",
    "device.address.help": (
        "Una dirección única para este dispositivo dentro del túnel WireGuard."
    ),
    "device.endpoint.title": "Endpoint del servidor",
    "device.endpoint.placeholder": "p. ej. 192.168.0.150:51820",
    "device.endpoint.help": (
        "La dirección en la que el dispositivo puede encontrar este túnel WireGuard."
    ),
    "device.routing.title": "¿Qué debe pasar por la VPN?",
    "device.routing.remote": "Solo la red de este túnel",
    "device.routing.full": "Todo el tráfico de Internet",
    "device.routing.custom": "Configuración personalizada",
    "device.routing.default_help": (
        "La opción más segura para acceder a dispositivos de la red VPN."
    ),
    "device.routing.remote_help": (
        "Solo el tráfico hacia la red indicada pasará por la VPN."
    ),
    "device.routing.full_help": (
        "Todo el tráfico IPv4 e IPv6 del dispositivo se dirigirá por la VPN."
    ),
    "device.routing.custom_help": (
        "Puedes introducir varias redes separadas por comas."
    ),
    "device.allowed.title": "Redes disponibles mediante la VPN",
    "device.allowed.placeholder": "p. ej. 10.99.0.0/24",
    "device.allowed.help": (
        "Introduce una o varias redes separadas por comas."
    ),
    "device.dns.title": "DNS",
    "device.dns.system": "No cambiar DNS",
    "device.dns.custom": "DNS personalizado",
    "device.dns_server.title": "Servidor DNS",
    "device.dns_server.placeholder": "p. ej. 1.1.1.1",
    "device.dns_server.help": (
        "DNS opcional utilizado durante la conexión mediante este túnel."
    ),
    "device.keepalive.title": "Mantener la conexión activa detrás de NAT",
    "device.keepalive.help": (
        "Recomendado para iPhone, iPad, portátiles y dispositivos móviles. Valor: 25 s."
    ),
    "device.cancel": "Cancelar",
    "device.create": "Crear dispositivo",
    "device.validation.name_missing": "Introduce un nombre de dispositivo.",
    "device.validation.address_missing": "Introduce la dirección VPN del dispositivo.",
    "device.validation.address_invalid": "La dirección del dispositivo no es válida.",
    "device.validation.endpoint_missing": "Introduce el endpoint del servidor.",
    "device.validation.endpoint_port": "El endpoint debe incluir un puerto.",
    "device.validation.network_missing": "Introduce una red disponible mediante la VPN.",
    "device.validation.dns_missing": "Introduce la dirección del servidor DNS.",
    "device.status.ready": "La configuración del dispositivo está lista.",

    "global.refreshing": "Actualizando…",
    "global.read_error": "Error al leer WireGuard",
    "global.active_tunnels.one": "{count} túnel activo",
    "global.active_tunnels.other": "{count} túneles activos",

    "peer.active_empty": "El túnel está activo, pero no se han devuelto peers.",
    "peer.count.one": "{count} peer",
    "peer.count.other": "{count} peers",
    "peer.no_tunnel_selected": "No hay ningún túnel seleccionado.",
})

STRINGS.update({
    "config_editor.window_title": "Editar configuración — {tunnel}",
    "config_editor.title": "Configuración: {tunnel}",
    "config_editor.description": (
        "Estás editando directamente el archivo de configuración de WireGuard. "
        "Las claves privadas son visibles en esta ventana."
    ),
    "config_editor.checking": "Comprobando la configuración…",
    "config_editor.validate": "Validar",
    "config_editor.cancel": "Cancelar",
    "config_editor.save": "Guardar",

    "config_editor.unsaved": "Cambios sin guardar",
    "config_editor.changed": (
        "La configuración ha cambiado — ejecuta la validación."
    ),
    "config_editor.more": " (+{count} más)",

    "config_editor.valid_warning": (
        "La configuración es válida. Advertencia: {message}{suffix}"
    ),
    "config_editor.valid": "La configuración es válida.",

    "config_editor.invalid_title": "Configuración no válida",
    "config_editor.invalid_body": (
        "La configuración contiene errores. "
        "Corrígelos antes de guardar."
    ),

    "config_editor.discard_title": "Cambios sin guardar",
    "config_editor.discard_body": (
        "La configuración contiene cambios sin guardar.\n\n"
        "¿Seguro que quieres descartarlos?"
    ),
    "config_editor.discard": "Descartar",
    "config_editor.keep_editing": "Cancelar",
})

STRINGS.update({
    "qr.window_title": "Configuración de WireGuard",
    "qr.heading": "Escanea el código en la aplicación WireGuard",
    "qr.help": (
        "En tu iPad o iPhone, abre WireGuard, selecciona "
        "«Add a Tunnel» → «Create from QR Code» y escanea el código."
    ),
    "qr.warning": (
        "Este código contiene la clave privada de la configuración. "
        "Trátala como una contraseña."
    ),
    "qr.done": "Listo",
})

STRINGS.update({
    "peer_card.show_qr": "Mostrar QR",
    "peer_card.export": 'Exportar configuración',
    "peer_card.edit_peer": 'Edit peer',
    "peer_card.copy_public_key": 'Copy PublicKey',
    "peer_card.edit_peer_description": 'Edit the WireGuard parameters for this peer.',
    "peer_card.peer_not_found": "Peer was not found in the tunnel configuration.",
    "peer_card.revoke": 'Revocar acceso',
    "peer_card.revoke_confirm": '¿Revocar el acceso de «{name}»?',
    "peer_card.rename": 'Cambiar nombre',
    "peer_card.rename_prompt": 'Nuevo nombre del dispositivo:',
    "peer_card.endpoint": "ENDPOINT",
    "peer_card.allowed_ips": "IPS PERMITIDAS",
    "peer_card.public_key": "CLAVE PÚBLICA",
    "peer_card.handshake": "HANDSHAKE",

    "peer_card.no_handshake": "Sin handshake",
    "peer_card.connected": "CONECTADO",
    "peer_card.inactive": "INACTIVO",
    "peer_card.revoked": 'ACCESO REVOCADO',
    "peer_card.status_no_handshake": "SIN HANDSHAKE",
    "peer_card.tunnel_disconnected": 'TÚNEL DESCONECTADO',

    "peer_card.seconds_ago": "hace {count} s",
    "peer_card.minutes_ago": "hace {count} min",
    "peer_card.hours_ago": "hace {count} h",
    "peer_card.days_ago": "hace {count} d",

    "peer_card.rx": "RX",
    "peer_card.tx": "TX",
})

STRINGS.update({
    "editor.no_changes_title": "Sin cambios",
    "editor.no_changes_body": "La configuración no se ha modificado.",

    "editor.active_title": "Túnel activo",
    "editor.active_text": "El túnel «{tunnel}» está activo.",
    "editor.active_info": (
        "El túnel debe reiniciarse para que los cambios de "
        "configuración surtan efecto."
    ),
    "editor.save_only": "Guardar sin reiniciar",
    "editor.save_restart": "Guardar y reiniciar",
    "editor.cancel": "Cancelar",

    "editor.restart_success_title": "Túnel reiniciado",
    "editor.restart_success_body": (
        "La configuración se ha guardado y el túnel se ha reiniciado."
    ),
    "editor.previous_backup": (
        "\n\nCopia de seguridad de la configuración anterior:\n{path}"
    ),

    "editor.restart_failed_title": "Error al reiniciar el túnel",
    "editor.restart_failed_body": (
        "La configuración se guardó, pero no se pudo reiniciar el túnel."
    ),
    "editor.restore_previous": "Restaurar configuración anterior",
    "editor.close": "Cerrar",

    "editor.restore_failed_title": "No se pudo restaurar la configuración",

    "editor.restored_title": "Configuración restaurada",
    "editor.restored_body": "La configuración anterior se ha restaurado.",
    "editor.recovery_backup": (
        "\n\nTambién se creó una copia de seguridad de la configuración "
        "que se acaba de revertir:\n{path}"
    ),
    "editor.retry_restart": (
        "\n\n¿Quieres intentar reiniciar el túnel de nuevo?"
    ),

    "editor.still_down_title": "El túnel sigue sin estar disponible",
    "editor.still_down_body": (
        "La configuración anterior se restauró, pero el túnel "
        "sigue sin poder reiniciarse.\n\n{error}"
    ),
    "editor.restored_restarted_body": (
        "La configuración anterior se restauró y el túnel se reinició."
    ),

    "editor.saved_title": "Configuración guardada",
    "editor.saved_body": "La configuración se ha guardado.",
    "editor.backup_created": "\n\nCopia de seguridad creada:\n{path}",
    "editor.restart_pending": (
        "\n\nEl túnel sigue utilizando la configuración anterior. "
        "Los cambios surtirán efecto después de reiniciarlo."
    ),
})

STRINGS.update({
    "tunnel.disconnected_status": "○ DESCONECTADO",
    "metric.handshake_title": "Handshake",
    "metric.handshake_description": "Última actividad de los peers",
    "peer.section_title": "PEERS",
    "peer.connect_button": "Conectar",
    "peer.zero": "0 peers",

    "context.undo": "Deshacer",
    "context.redo": "Rehacer",
    "context.cut": "Cortar",
    "context.copy": "Copiar",
    "context.paste": "Pegar",
    "context.delete": "Eliminar",
    "context.select_all": "Seleccionar todo",
})

STRINGS.update({
    "actions.name_empty": "El nombre del túnel no puede estar vacío.",
    "actions.name_invalid": (
        "Nombre de túnel no válido.\n\n"
        "Solo se permiten letras, números y los siguientes caracteres: _ . -\n"
        "Longitud máxima: 15 caracteres."
    ),
    "actions.name_exists": "El túnel «{name}» ya existe.",

    "actions.created_title": "Túnel creado",
    "actions.created_body": "Se ha creado el túnel «{name}».",

    "actions.device_add_failed_title": "No se pudo añadir el dispositivo",

    "actions.delete_title": "Eliminar túnel",
    "actions.delete_active_body": (
        "No se puede eliminar un túnel activo.\n\n"
        "Desconéctalo primero."
    ),
    "actions.delete_confirm_body": (
        "¿Seguro que quieres eliminar el túnel «{tunnel}»?\n\n"
        "El archivo de configuración se eliminará de /etc/wireguard."
    ),

    "actions.deleted_title": "Túnel eliminado",
    "actions.deleted_body": "Se ha eliminado el túnel «{tunnel}».",
})

STRINGS.update({
    'validation.tunnel_name': 'El nombre del túnel solo puede contener letras, números, puntos, guiones bajos y guiones, y debe tener entre 1 y 15 caracteres.',
    'validation.interface_private_key_missing': 'Falta la clave privada de la interfaz.',
    'validation.interface_private_key_invalid': 'La clave privada no es una clave WireGuard Base64 válida de 32 bytes.',
    'validation.interface_address_missing': 'La interfaz no tiene ninguna dirección IP configurada.',
    'validation.interface_address_invalid': 'Dirección de interfaz no válida: {address}',
    'validation.interface_dns_invalid': 'Servidor DNS no válido: {dns}',
    'validation.interface_listen_port': 'ListenPort debe ser un número entre 1 y 65535.',
    'validation.interface_mtu': 'MTU debe ser un número entre 576 y 65535.',
    'validation.peer_public_key_missing': 'Peer {peer}: falta la clave pública.',
    'validation.peer_public_key_invalid': 'Peer {peer}: la clave pública tiene un formato no válido.',
    'validation.peer_preshared_key_invalid': 'Peer {peer}: PresharedKey tiene un formato no válido.',
    'validation.peer_allowed_missing': 'Peer {peer}: falta AllowedIPs.',
    'validation.peer_allowed_invalid': 'Peer {peer}: AllowedIPs no válido: {value}',
    'validation.peer_endpoint_invalid': 'Peer {peer}: el endpoint debe tener el formato host:port o [IPv6]:port.',
    'validation.peer_keepalive_invalid': 'Peer {peer}: PersistentKeepalive debe ser un número entre 0 y 65535.',
    'parser.interface_duplicate': 'La configuración solo puede contener una sección [Interface].',
    'parser.interface_before_peer': 'La sección [Interface] debe aparecer antes que las secciones [Peer].',
    'parser.peer_before_interface': 'Una sección [Peer] no puede aparecer antes de la sección [Interface].',
    'parser.unknown_section': 'Sección desconocida [{section}].',
    'parser.option_outside_section': 'La opción se encuentra fuera de una sección.',
    'parser.interface_missing': 'Falta la sección obligatoria [Interface].',
    'parser.section_header_invalid': 'Encabezado de sección no válido.',
    'parser.section_name_empty': 'El nombre de la sección está vacío.',
    'parser.option_expected': 'Se esperaba una opción con el formato Clave = Valor.',
    'parser.option_name_empty': 'El nombre de la opción está vacío.',
    'parser.line_error': 'Línea {line}: {message}',
})

STRINGS.update({
    'backend.invalid_tunnel_name': 'Nombre de túnel no válido.',
    'backend.timeout': 'La autorización o la operación agotó el tiempo de espera.',
    'backend.pkexec_missing': 'No se encontró el programa pkexec.',
    'backend.authorization_cancelled': 'La autorización fue cancelada.',
    'backend.authorization_failed': 'La autorización falló.',
    'backend.helper_no_response': 'El helper no devolvió ninguna respuesta.',
    'backend.helper_invalid_json': 'El helper devolvió una respuesta no válida.',
    'backend.helper_invalid_format': 'El helper devolvió una respuesta con un formato no válido.',
    'backend.operation_failed': 'La operación falló.',
    'backend.invalid_tunnel_list': 'El helper devolvió una lista de túneles no válida.',
    'backend.invalid_snapshot': 'El helper devolvió un snapshot no válido.',
    'backend.config_missing': 'El helper no devolvió contenido de configuración.',
    'backend.private_key_generate_failed': 'No se pudo generar la clave privada de WireGuard.',
    'backend.genkey_failed': 'El comando wg genkey falló.',
    'backend.genkey_empty': 'wg genkey devolvió una clave vacía.',
    'backend.private_key_empty': 'La clave privada no puede estar vacía.',
    'backend.public_key_generate_failed': 'No se pudo derivar la clave pública.',
    'backend.pubkey_failed': 'El comando wg pubkey falló.',
    'backend.pubkey_empty': 'wg pubkey devolvió una clave vacía.',
    'backend.config_empty': 'La configuración no puede estar vacía.',
    'backend.config_nul': 'La configuración contiene un carácter NUL no permitido.',
    'backend.invalid_backup_name': 'Nombre de archivo de copia de seguridad no válido.',
    'client_store.client_exists': 'El cliente «{name}» ya está guardado.',
    'provisioning.server_private_key_missing': 'La configuración del servidor no contiene PrivateKey.',
    'serializer.unsupported_line_type': 'Tipo de línea no compatible: {kind}',
    'error.with_detail': '{message}\n\nDetalles: {detail}',
})
