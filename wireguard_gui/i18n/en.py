STRINGS = {
    "language.name": "English",

    "app.subtitle": "Secure tunnel control",
    "app.checking": "Checking…",
    "global.no_active_tunnels": "○ No active tunnels",

    "sidebar.tunnels": "TUNNELS",
    "sidebar.add_tunnel": "+ Add tunnel",
    "sidebar.refresh": "Refresh",

    "tunnel.active": "● INTERFACE ACTIVE",
    "tunnel.active_description": "The WireGuard interface is active.",
    "tunnel.disconnected": "○ DISCONNECTED",
    "tunnel.disconnected_description": "The tunnel is currently disabled.",
    "tunnel.select": "Select a tunnel",
    "tunnel.select_help": "Select a tunnel from the list on the left.",
    "tunnel.connect": "Connect",
    "tunnel.disconnect": "Disconnect",
    "tunnel.card_active": "Active",
    "tunnel.card_disconnected": "Disconnected",

    "tunnel.edit": "Edit configuration",
    "tunnel.delete": "Delete tunnel",

    "metric.address_title": "Address",
    "metric.handshake_title": "Handshake",
    "metric.rx_title": "Received",
    "metric.tx_title": "Sent",

    "metric.address": "Interface address",
    "metric.handshake": "Latest peer activity",
    "metric.rx": "Data received",
    "metric.tx": "Data sent",

    "peer.heading": "PEERS",
    "peer.add_device": "+ Add device",
    "peer.connect_hint": (
        "Connect the tunnel to see peer information."
    ),
}

STRINGS.update({
    "wizard.window_title": "New tunnel — {name}",
    "wizard.title": "Configure a new tunnel",
    "wizard.description": (
        "Enter the basic information. Binary Link Armor will prepare "
        "the WireGuard configuration for you."
    ),

    "wizard.interface.title": "This device",
    "wizard.interface.help": (
        "This is the address this device will use inside the VPN. "
        "You usually receive it from the VPN administrator or "
        "from the server configuration."
    ),
    "wizard.address.title": "This device's VPN address",
    "wizard.address.help": (
        "This is not the VPN server address. It is the private address "
        "assigned to this device inside the tunnel."
    ),

    "wizard.dns_mode.title": "Which DNS should be used?",
    "wizard.dns_mode.system": "Use system DNS",
    "wizard.dns_mode.custom": "Use custom DNS",
    "wizard.dns_mode.system_help": (
        "The simplest option. The system will keep its current DNS settings."
    ),
    "wizard.dns_mode.custom_help": (
        "The tunnel will use the DNS server you specify."
    ),
    "wizard.dns.title": "Custom DNS server",
    "wizard.dns.help": (
        "Enter the DNS server address to use while the tunnel is active."
    ),

    "wizard.peer.title": "Remote side",
    "wizard.peer.help": (
        "This is the WireGuard server or another device you want "
        "to establish the connection with."
    ),
    "wizard.public_key.title": "Server / remote device public key",
    "wizard.public_key.placeholder": "paste the 44-character WireGuard key",
    "wizard.public_key.help": (
        "You need the public key of the device you want to connect to. "
        "You usually receive it from the VPN administrator or find it "
        "in the server configuration."
    ),
    "wizard.endpoint.title": "Server address",
    "wizard.endpoint.help": (
        "Enter the server hostname or IP address and WireGuard port. "
        "You usually receive this information from the VPN administrator."
    ),

    "wizard.routing.title": "What should go through the VPN?",
    "wizard.routing.remote": "Only the selected network",
    "wizard.routing.full": "All internet traffic",
    "wizard.routing.custom": "Custom settings",
    "wizard.routing.remote_help": (
        "The most common option. Internet access works normally, while only "
        "traffic to the selected network goes through the VPN."
    ),
    "wizard.routing.full_help": (
        "All IPv4 and IPv6 traffic will be sent through the VPN."
    ),
    "wizard.routing.custom_help": "Mode for advanced users.",

    "wizard.allowed.title": "Remote network",
    "wizard.allowed.help": (
        "Enter the network available on the remote side of the tunnel."
    ),
    "wizard.allowed.custom_help": (
        "Enter one or more networks separated by commas."
    ),

    "wizard.keepalive.title": "Help keep the connection alive behind a router/NAT",
    "wizard.keepalive.help": (
        "Recommended for laptops, home networks and mobile devices. "
        "Binary Link Armor will use a value of 25 seconds."
    ),

    "wizard.advanced": "Advanced mode",
    "wizard.cancel": "Cancel",
    "wizard.create": "Create tunnel",

    "wizard.validation.public_key": (
        "The public key must be a valid 44-character WireGuard key."
    ),
    "wizard.validation.endpoint": (
        "Enter an address with a port, e.g. vpn.example.com:51820."
    ),
    "wizard.validation.allowed": (
        "Enter a valid address or network, e.g. 10.10.0.0/24."
    ),
    "wizard.validation.keepalive": (
        "Enter a number of seconds from 0 to 65535."
    ),

    "wizard.validation.public_key_ok": "The public key looks valid.",
    "wizard.validation.endpoint_ok": "The server address looks valid.",
    "wizard.validation.address_missing": (
        "Enter this device's VPN address, e.g. 10.10.0.2/24."
    ),
    "wizard.validation.endpoint_missing": (
        "Enter the server address and port, e.g. vpn.example.com:51820."
    ),
    "wizard.validation.network_missing": (
        "Enter a network available through the VPN, e.g. 10.10.0.0/24."
    ),
    "wizard.validation.dns_missing": (
        "Enter a DNS server address, e.g. 1.1.1.1."
    ),

    "wizard.status.errors": "Complete or correct the highlighted fields.",
    "wizard.status.warnings": (
        "The configuration can be created, but check the warnings."
    ),
    "wizard.status.ready": "The configuration is ready.",

    "wizard.advanced_title": "New tunnel — {name} — advanced mode",
})

STRINGS.update({
    "add_tunnel.title": "Add tunnel",
    "add_tunnel.prompt": "New tunnel name:",
    "add_tunnel.ok": "OK",
    "add_tunnel.cancel": "Cancel",

    "wizard.address.placeholder": "e.g. 10.10.0.2/24",
    "wizard.dns.placeholder": "e.g. 1.1.1.1",
    "wizard.endpoint.placeholder": "e.g. vpn.example.com:51820",
    "wizard.allowed.placeholder": "e.g. 10.10.0.0/24",
    "wizard.allowed.custom_placeholder": (
        "e.g. 10.10.0.0/24, 172.16.0.0/16"
    ),
})

STRINGS.update({
    "device.window_title": "Add device — {tunnel}",
    "device.title": "Add device",
    "device.description": (
        "Create a new peer for tunnel “{tunnel}”. Binary Link Armor "
        "will generate the keys and QR configuration."
    ),

    "device.name.title": "Device name",
    "device.name.placeholder": "e.g. client-device",
    "device.name.help": (
        "This name will be used by Binary Link Armor to identify the device."
    ),

    "device.address.title": "Device VPN address",
    "device.address.placeholder": "e.g. 10.99.0.3/32",
    "device.address.help": (
        "A unique address for this device inside the WireGuard tunnel."
    ),

    "device.endpoint.title": "Server endpoint",
    "device.endpoint.placeholder": "e.g. 192.168.0.150:51820",
    "device.endpoint.help": (
        "The address where the device can reach this WireGuard tunnel."
    ),

    "device.routing.title": "What should go through the VPN?",
    "device.routing.remote": "Only this tunnel's network",
    "device.routing.full": "All internet traffic",
    "device.routing.custom": "Custom settings",
    "device.routing.default_help": (
        "The safest option for accessing devices on the VPN network."
    ),
    "device.routing.remote_help": (
        "Only traffic to the specified network will go through the VPN."
    ),
    "device.routing.full_help": (
        "All IPv4 and IPv6 traffic from the device will be routed through the VPN."
    ),
    "device.routing.custom_help": (
        "You can enter several networks separated by commas."
    ),

    "device.allowed.title": "Networks available through the VPN",
    "device.allowed.placeholder": "e.g. 10.99.0.0/24",
    "device.allowed.help": (
        "Enter one or more networks separated by commas."
    ),

    "device.dns.title": "DNS",
    "device.dns.system": "Do not change DNS",
    "device.dns.custom": "Custom DNS",
    "device.dns_server.title": "DNS server",
    "device.dns_server.placeholder": "e.g. 1.1.1.1",
    "device.dns_server.help": (
        "Optional DNS used while connected through this tunnel."
    ),

    "device.keepalive.title": "Help keep the connection alive behind NAT",
    "device.keepalive.help": (
        "Recommended for iPhone, iPad, laptops and mobile devices. Value: 25 s."
    ),

    "device.cancel": "Cancel",
    "device.create": "Create device",

    "device.validation.name_missing": "Enter a device name.",
    "device.validation.address_missing": "Enter the device VPN address.",
    "device.validation.address_invalid": "The device address is invalid.",
    "device.validation.endpoint_missing": "Enter the server endpoint.",
    "device.validation.endpoint_port": "The endpoint must include a port.",
    "device.validation.network_missing": "Enter a network available through the VPN.",
    "device.validation.dns_missing": "Enter the DNS server address.",
    "device.status.ready": "The device configuration is ready.",
})

STRINGS.update({
    "global.refreshing": "Refreshing…",
    "global.read_error": "WireGuard read error",

    "global.active_tunnels.one": "{count} active tunnel",
    "global.active_tunnels.other": "{count} active tunnels",

    "peer.active_empty": (
        "The tunnel is active, but no peers were returned."
    ),
    "peer.count.one": "{count} peer",
    "peer.count.other": "{count} peers",
    "peer.no_tunnel_selected": "No tunnel selected.",
})

STRINGS.update({
    "config_editor.window_title": "Edit configuration — {tunnel}",
    "config_editor.title": "Configuration: {tunnel}",
    "config_editor.description": (
        "You are editing the WireGuard configuration file directly. "
        "Private keys are visible in this window."
    ),
    "config_editor.checking": "Checking configuration…",
    "config_editor.validate": "Validate",
    "config_editor.cancel": "Cancel",
    "config_editor.save": "Save",

    "config_editor.unsaved": "Unsaved changes",
    "config_editor.changed": (
        "The configuration has changed — run validation."
    ),
    "config_editor.more": " (+{count} more)",

    "config_editor.valid_warning": (
        "Configuration is valid. Warning: {message}{suffix}"
    ),
    "config_editor.valid": "The configuration is valid.",

    "config_editor.invalid_title": "Invalid configuration",
    "config_editor.invalid_body": (
        "The configuration contains errors. "
        "Fix them before saving."
    ),

    "config_editor.discard_title": "Unsaved changes",
    "config_editor.discard_body": (
        "The configuration contains unsaved changes.\n\n"
        "Are you sure you want to discard them?"
    ),
    "config_editor.discard": "Discard",
    "config_editor.keep_editing": "Cancel",
})

STRINGS.update({
    "qr.window_title": "WireGuard configuration",
    "qr.heading": "Scan the code in the WireGuard app",
    "qr.help": (
        "On your iPad or iPhone, open WireGuard, choose "
        "“Add a Tunnel” → “Create from QR Code”, then scan the code."
    ),
    "qr.warning": (
        "This code contains the private key for the configuration. "
        "Treat it like a password."
    ),
    "qr.done": "Done",
})

STRINGS.update({
    "peer_card.show_qr": "Show QR",
    "peer_card.export": 'Export configuration',
    "peer_card.edit_peer": 'Edit peer',
    "peer_card.copy_public_key": 'Copy PublicKey',
    "peer_card.edit_peer_description": 'Edit the WireGuard parameters for this peer.',
    "peer_card.peer_not_found": "Peer was not found in the tunnel configuration.",
    "peer_card.revoke": 'Revoke access',
    "peer_card.revoke_confirm": 'Revoke access for “{name}”?',
    "peer_card.rename": 'Rename',
    "peer_card.rename_prompt": 'New device name:',
    "peer_card.endpoint": "ENDPOINT",
    "peer_card.allowed_ips": "ALLOWED IPS",
    "peer_card.public_key": "PUBLIC KEY",
    "peer_card.handshake": "HANDSHAKE",

    "peer_card.no_handshake": "No handshake",
    "peer_card.connected": "CONNECTED",
    "peer_card.inactive": "INACTIVE",
    "peer_card.revoked": 'ACCESS REVOKED',
    "peer_card.status_no_handshake": "NO HANDSHAKE",
    "peer_card.tunnel_disconnected": 'TUNNEL DISCONNECTED',

    "peer_card.seconds_ago": "{count} s ago",
    "peer_card.minutes_ago": "{count} min ago",
    "peer_card.hours_ago": "{count} h ago",
    "peer_card.days_ago": "{count} d ago",

    "peer_card.rx": "RX",
    "peer_card.tx": "TX",
})

STRINGS.update({
    "editor.no_changes_title": "No changes",
    "editor.no_changes_body": "The configuration has not been changed.",

    "editor.active_title": "Active tunnel",
    "editor.active_text": "Tunnel “{tunnel}” is active.",
    "editor.active_info": (
        "The tunnel must be restarted for configuration changes "
        "to take effect."
    ),
    "editor.save_only": "Save without restarting",
    "editor.save_restart": "Save and restart",
    "editor.cancel": "Cancel",

    "editor.restart_success_title": "Tunnel restarted",
    "editor.restart_success_body": (
        "The configuration has been saved and the tunnel restarted."
    ),
    "editor.previous_backup": (
        "\n\nPrevious configuration backup:\n{path}"
    ),

    "editor.restart_failed_title": "Tunnel restart failed",
    "editor.restart_failed_body": (
        "The configuration was saved, but the tunnel could not be restarted."
    ),
    "editor.restore_previous": "Restore previous configuration",
    "editor.close": "Close",

    "editor.restore_failed_title": "Could not restore configuration",

    "editor.restored_title": "Configuration restored",
    "editor.restored_body": "The previous configuration has been restored.",
    "editor.recovery_backup": (
        "\n\nThe configuration that was just rolled back was also backed up:\n"
        "{path}"
    ),
    "editor.retry_restart": (
        "\n\nWould you like to try restarting the tunnel again?"
    ),

    "editor.still_down_title": "Tunnel still unavailable",
    "editor.still_down_body": (
        "The previous configuration was restored, but restarting "
        "the tunnel still failed.\n\n{error}"
    ),
    "editor.restored_restarted_body": (
        "The previous configuration was restored and the tunnel restarted."
    ),

    "editor.saved_title": "Configuration saved",
    "editor.saved_body": "The configuration has been saved.",
    "editor.backup_created": "\n\nBackup created:\n{path}",
    "editor.restart_pending": (
        "\n\nThe tunnel is still running with the previous configuration. "
        "The changes will take effect after it is restarted."
    ),
})

STRINGS.update({
    "tunnel.disconnected_status": "○ DISCONNECTED",
    "metric.handshake_title": "Handshake",
    "metric.handshake_description": "Last peer activity",
    "peer.section_title": "PEERS",
    "peer.connect_button": "Connect",
    "peer.zero": "0 peers",

    "context.undo": "Undo",
    "context.redo": "Redo",
    "context.cut": "Cut",
    "context.copy": "Copy",
    "context.paste": "Paste",
    "context.delete": "Delete",
    "context.select_all": "Select all",
})

STRINGS.update({
    "actions.name_empty": "The tunnel name cannot be empty.",
    "actions.name_invalid": (
        "Invalid tunnel name.\n\n"
        "Only letters, numbers and the following characters are allowed: _ . -\n"
        "Maximum length: 15 characters."
    ),
    "actions.name_exists": "Tunnel “{name}” already exists.",

    "actions.created_title": "Tunnel created",
    "actions.created_body": "Tunnel “{name}” has been created.",

    "actions.device_add_failed_title": "Could not add device",

    "actions.delete_title": "Delete tunnel",
    "actions.delete_active_body": (
        "An active tunnel cannot be deleted.\n\n"
        "Disconnect it first."
    ),
    "actions.delete_confirm_body": (
        "Are you sure you want to delete tunnel “{tunnel}”?\n\n"
        "The configuration file will be removed from /etc/wireguard."
    ),

    "actions.deleted_title": "Tunnel deleted",
    "actions.deleted_body": "Tunnel “{tunnel}” has been deleted.",
})

STRINGS.update({
    "validation.tunnel_name": (
        "The tunnel name may contain only letters, numbers, dots, "
        "underscores and hyphens, and must be 1 to 15 characters long."
    ),
    "validation.interface_private_key_missing": (
        "The interface private key is missing."
    ),
    "validation.interface_private_key_invalid": (
        "The private key is not a valid 32-byte WireGuard Base64 key."
    ),
    "validation.interface_address_missing": (
        "The interface has no IP address configured."
    ),
    "validation.interface_address_invalid": (
        "Invalid interface address: {address}"
    ),
    "validation.interface_dns_invalid": (
        "Invalid DNS server: {dns}"
    ),
    "validation.interface_listen_port": (
        "ListenPort must be a number from 1 to 65535."
    ),
    "validation.interface_mtu": (
        "MTU must be a number from 576 to 65535."
    ),

    "validation.peer_public_key_missing": (
        "Peer {peer}: public key is missing."
    ),
    "validation.peer_public_key_invalid": (
        "Peer {peer}: public key has an invalid format."
    ),
    "validation.peer_preshared_key_invalid": (
        "Peer {peer}: PresharedKey has an invalid format."
    ),
    "validation.peer_allowed_missing": (
        "Peer {peer}: AllowedIPs is missing."
    ),
    "validation.peer_allowed_invalid": (
        "Peer {peer}: invalid AllowedIPs: {value}"
    ),
    "validation.peer_endpoint_invalid": (
        "Peer {peer}: endpoint must use the format host:port "
        "or [IPv6]:port."
    ),
    "validation.peer_keepalive_invalid": (
        "Peer {peer}: PersistentKeepalive must be a number "
        "from 0 to 65535."
    ),

    "parser.interface_duplicate": (
        "The configuration may contain only one [Interface] section."
    ),
    "parser.interface_before_peer": (
        "The [Interface] section must appear before [Peer] sections."
    ),
    "parser.peer_before_interface": (
        "A [Peer] section cannot appear before the [Interface] section."
    ),
    "parser.unknown_section": (
        "Unknown section [{section}]."
    ),
    "parser.option_outside_section": (
        "The option is outside a section."
    ),
    "parser.interface_missing": (
        "Required [Interface] section is missing."
    ),
    "parser.section_header_invalid": (
        "Invalid section header."
    ),
    "parser.section_name_empty": (
        "The section name is empty."
    ),
    "parser.option_expected": (
        "Expected an option in the form Key = Value."
    ),
    "parser.option_name_empty": (
        "The option name is empty."
    ),
    "parser.line_error": (
        "Line {line}: {message}"
    ),
})

STRINGS.update({
    "validation.tunnel_name": (
        "The tunnel name may contain only letters, numbers, dots, "
        "underscores and hyphens, and must be 1 to 15 characters long."
    ),
    "validation.interface_private_key_missing": (
        "The interface private key is missing."
    ),
    "validation.interface_private_key_invalid": (
        "The private key is not a valid 32-byte WireGuard Base64 key."
    ),
    "validation.interface_address_missing": (
        "The interface has no IP address configured."
    ),
    "validation.interface_address_invalid": (
        "Invalid interface address: {address}"
    ),
    "validation.interface_dns_invalid": (
        "Invalid DNS server: {dns}"
    ),
    "validation.interface_listen_port": (
        "ListenPort must be a number from 1 to 65535."
    ),
    "validation.interface_mtu": (
        "MTU must be a number from 576 to 65535."
    ),

    "validation.peer_public_key_missing": (
        "Peer {peer}: public key is missing."
    ),
    "validation.peer_public_key_invalid": (
        "Peer {peer}: public key has an invalid format."
    ),
    "validation.peer_preshared_key_invalid": (
        "Peer {peer}: PresharedKey has an invalid format."
    ),
    "validation.peer_allowed_missing": (
        "Peer {peer}: AllowedIPs is missing."
    ),
    "validation.peer_allowed_invalid": (
        "Peer {peer}: invalid AllowedIPs: {value}"
    ),
    "validation.peer_endpoint_invalid": (
        "Peer {peer}: endpoint must use the format host:port "
        "or [IPv6]:port."
    ),
    "validation.peer_keepalive_invalid": (
        "Peer {peer}: PersistentKeepalive must be a number "
        "from 0 to 65535."
    ),

    "parser.interface_duplicate": (
        "The configuration may contain only one [Interface] section."
    ),
    "parser.interface_before_peer": (
        "The [Interface] section must appear before [Peer] sections."
    ),
    "parser.peer_before_interface": (
        "A [Peer] section cannot appear before the [Interface] section."
    ),
    "parser.unknown_section": (
        "Unknown section [{section}]."
    ),
    "parser.option_outside_section": (
        "The option is outside a section."
    ),
    "parser.interface_missing": (
        "Required [Interface] section is missing."
    ),
    "parser.section_header_invalid": (
        "Invalid section header."
    ),
    "parser.section_name_empty": (
        "The section name is empty."
    ),
    "parser.option_expected": (
        "Expected an option in the form Key = Value."
    ),
    "parser.option_name_empty": (
        "The option name is empty."
    ),
    "parser.line_error": (
        "Line {line}: {message}"
    ),
})

STRINGS.update({
    "backend.invalid_tunnel_name": "Invalid tunnel name.",
    "backend.timeout": "Authorization or operation timed out.",
    "backend.pkexec_missing": "The pkexec program was not found.",
    "backend.authorization_cancelled": "Authorization was cancelled.",
    "backend.authorization_failed": "Authorization failed.",
    "backend.helper_no_response": "The helper did not return a response.",
    "backend.helper_invalid_json": "The helper returned an invalid response.",
    "backend.helper_invalid_format": "The helper returned a response in an invalid format.",
    "backend.operation_failed": "The operation failed.",
    "backend.invalid_tunnel_list": "The helper returned an invalid tunnel list.",
    "backend.invalid_snapshot": "The helper returned an invalid snapshot.",
    "backend.config_missing": "The helper did not return configuration content.",
    "backend.private_key_generate_failed": "Failed to generate the WireGuard private key.",
    "backend.genkey_failed": "The wg genkey command failed.",
    "backend.genkey_empty": "wg genkey returned an empty key.",
    "backend.private_key_empty": "The private key cannot be empty.",
    "backend.public_key_generate_failed": "Failed to derive the public key.",
    "backend.pubkey_failed": "The wg pubkey command failed.",
    "backend.pubkey_empty": "wg pubkey returned an empty key.",
    "backend.config_empty": "The configuration cannot be empty.",
    "backend.config_nul": "The configuration contains a forbidden NUL character.",
    "backend.invalid_backup_name": "Invalid backup file name.",
    "client_store.client_exists": "Client “{name}” is already saved.",
    "provisioning.server_private_key_missing": "The server configuration does not contain PrivateKey.",
    "serializer.unsupported_line_type": "Unsupported line type: {kind}",
    "error.with_detail": "{message}\\n\\nDetails: {detail}",

    "sidebar.import_tunnel": "Import tunnel",
    "import_tunnel.title": "Import tunnel",
    "import_tunnel.filter": "WireGuard configuration (*.conf);;All files (*)",
    "import_tunnel.name_invalid": (
        "The file name “{name}” cannot be used as a tunnel name. "
        "Use 1–15 characters: letters, numbers, underscore, hyphen or dot."
    ),
    "import_tunnel.utf8_error": (
        "The selected file is not valid UTF-8 text."
    ),
    "import_tunnel.read_error": (
        "Could not read the selected file.\n\n{error}"
    ),
    "import_tunnel.invalid_title": "Invalid WireGuard configuration",
    "import_tunnel.warning_title": "Configuration warning",
    "import_tunnel.warning_body": (
        "{message}\n\nImport this configuration anyway?"
    ),
    "import_tunnel.success_title": "Tunnel imported",
    "import_tunnel.success_body": (
        "Tunnel “{name}” was imported successfully."
    ),
})
