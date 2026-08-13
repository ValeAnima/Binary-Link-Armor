STRINGS = {
    "language.name": "Português",

    "app.subtitle": "Controlo seguro de túneis",
    "app.checking": "A verificar…",
    "global.no_active_tunnels": "○ Nenhum túnel ativo",

    "sidebar.tunnels": "TÚNEIS",
    "sidebar.add_tunnel": "+ Adicionar túnel",
    "sidebar.refresh": "Atualizar",

    "tunnel.active": "● INTERFACE ATIVA",
    "tunnel.active_description": "A interface WireGuard está ativa.",
    "tunnel.disconnected": "○ DESLIGADO",
    "tunnel.disconnected_description": "O túnel está atualmente desativado.",
    "tunnel.select": "Selecionar túnel",
    "tunnel.select_help": "Selecione um túnel na lista à esquerda.",
    "tunnel.connect": "Ligar",
    "tunnel.disconnect": "Desligar",
    "tunnel.card_active": "Ativo",
    "tunnel.card_disconnected": "Desligado",
    "tunnel.edit": "Editar configuração",
    "tunnel.delete": "Eliminar túnel",

    "metric.address_title": "Endereço",
    "metric.handshake_title": "Handshake",
    "metric.rx_title": "Recebido",
    "metric.tx_title": "Enviado",

    "metric.address": "Endereço da interface",
    "metric.handshake": "Última atividade dos peers",
    "metric.rx": "Dados recebidos",
    "metric.tx": "Dados enviados",

    "peer.heading": "PEERS",
    "peer.add_device": "+ Adicionar dispositivo",
    "peer.connect_hint": (
        "Ligue o túnel para ver as informações dos peers."
    ),
}

STRINGS.update({
    "add_tunnel.title": "Adicionar túnel",
    "add_tunnel.prompt": "Nome do novo túnel:",
    "add_tunnel.ok": "OK",
    "add_tunnel.cancel": "Cancelar",

    "wizard.window_title": "Novo túnel — {name}",
    "wizard.title": "Configurar um novo túnel",
    "wizard.description": (
        "Introduza as informações básicas. O Binary Link Armor preparará "
        "a configuração WireGuard por si."
    ),

    "wizard.interface.title": "Este dispositivo",
    "wizard.interface.help": (
        "Este é o endereço que este dispositivo utilizará dentro da VPN. "
        "Normalmente é fornecido pelo administrador da VPN ou encontra-se "
        "na configuração do servidor."
    ),
    "wizard.address.title": "Endereço VPN deste dispositivo",
    "wizard.address.placeholder": "por ex. 10.10.0.2/24",
    "wizard.address.help": (
        "Este não é o endereço do servidor VPN. É o endereço privado atribuído "
        "a este dispositivo dentro do túnel."
    ),

    "wizard.dns_mode.title": "Que DNS deve ser utilizado?",
    "wizard.dns_mode.system": "Utilizar DNS do sistema",
    "wizard.dns_mode.custom": "Utilizar DNS personalizado",
    "wizard.dns_mode.system_help": (
        "A opção mais simples. O sistema manterá as definições DNS atuais."
    ),
    "wizard.dns_mode.custom_help": (
        "O túnel utilizará o servidor DNS indicado."
    ),
    "wizard.dns.title": "Servidor DNS personalizado",
    "wizard.dns.placeholder": "por ex. 1.1.1.1",
    "wizard.dns.help": (
        "Introduza o endereço do servidor DNS a utilizar enquanto o túnel estiver ativo."
    ),

    "wizard.peer.title": "Extremidade remota",
    "wizard.peer.help": (
        "Este é o servidor WireGuard ou outro dispositivo com o qual pretende "
        "estabelecer a ligação."
    ),
    "wizard.public_key.title": "Chave pública do servidor / dispositivo remoto",
    "wizard.public_key.placeholder": "cole a chave WireGuard de 44 caracteres",
    "wizard.public_key.help": (
        "É necessária a chave pública do dispositivo ao qual pretende ligar-se. "
        "Normalmente é fornecida pelo administrador da VPN ou encontra-se "
        "na configuração do servidor."
    ),
    "wizard.endpoint.title": "Endereço do servidor",
    "wizard.endpoint.placeholder": "por ex. vpn.example.com:51820",
    "wizard.endpoint.help": (
        "Introduza o nome do servidor ou endereço IP e a porta WireGuard."
    ),

    "wizard.routing.title": "O que deve passar pela VPN?",
    "wizard.routing.remote": "Apenas a rede selecionada",
    "wizard.routing.full": "Todo o tráfego de Internet",
    "wizard.routing.custom": "Definições personalizadas",
    "wizard.routing.remote_help": (
        "A opção mais comum. O acesso à Internet funciona normalmente e apenas "
        "o tráfego para a rede selecionada passa pela VPN."
    ),
    "wizard.routing.full_help": (
        "Todo o tráfego IPv4 e IPv6 será enviado através da VPN."
    ),
    "wizard.routing.custom_help": "Modo para utilizadores avançados.",

    "wizard.allowed.title": "Rede remota",
    "wizard.allowed.placeholder": "por ex. 10.10.0.0/24",
    "wizard.allowed.custom_placeholder": "por ex. 10.10.0.0/24, 172.16.0.0/16",
    "wizard.allowed.help": (
        "Introduza a rede disponível do outro lado do túnel."
    ),
    "wizard.allowed.custom_help": (
        "Introduza uma ou mais redes separadas por vírgulas."
    ),

    "wizard.keepalive.title": "Manter a ligação ativa atrás de router/NAT",
    "wizard.keepalive.help": (
        "Recomendado para portáteis, redes domésticas e dispositivos móveis. "
        "O Binary Link Armor utilizará um valor de 25 segundos."
    ),

    "wizard.advanced": "Modo avançado",
    "wizard.cancel": "Cancelar",
    "wizard.create": "Criar túnel",

    "wizard.validation.public_key": (
        "A chave pública deve ser uma chave WireGuard válida de 44 caracteres."
    ),
    "wizard.validation.endpoint": (
        "Introduza um endereço com porta, por ex. vpn.example.com:51820."
    ),
    "wizard.validation.allowed": (
        "Introduza um endereço ou rede válida, por ex. 10.10.0.0/24."
    ),
    "wizard.validation.keepalive": "Introduza um número de segundos entre 0 e 65535.",
    "wizard.validation.public_key_ok": "A chave pública parece válida.",
    "wizard.validation.endpoint_ok": "O endereço do servidor parece válido.",
    "wizard.validation.address_missing": (
        "Introduza o endereço VPN deste dispositivo, por ex. 10.10.0.2/24."
    ),
    "wizard.validation.endpoint_missing": (
        "Introduza o endereço e a porta do servidor, por ex. vpn.example.com:51820."
    ),
    "wizard.validation.network_missing": (
        "Introduza uma rede acessível através da VPN, por ex. 10.10.0.0/24."
    ),
    "wizard.validation.dns_missing": (
        "Introduza o endereço de um servidor DNS, por ex. 1.1.1.1."
    ),

    "wizard.status.errors": "Preencha ou corrija os campos assinalados.",
    "wizard.status.warnings": (
        "A configuração pode ser criada, mas verifique os avisos."
    ),
    "wizard.status.ready": "A configuração está pronta.",

    "wizard.advanced_title": "Novo túnel — {name} — modo avançado",
})

STRINGS.update({
    "device.window_title": "Adicionar dispositivo — {tunnel}",
    "device.title": "Adicionar dispositivo",
    "device.description": (
        "Crie um novo peer para o túnel «{tunnel}». O Binary Link Armor "
        "irá gerar as chaves e a configuração QR."
    ),
    "device.name.title": "Nome do dispositivo",
    "device.name.placeholder": "por ex. client-device",
    "device.name.help": (
        "Este nome será utilizado pelo Binary Link Armor para identificar o dispositivo."
    ),
    "device.address.title": "Endereço VPN do dispositivo",
    "device.address.placeholder": "por ex. 10.99.0.3/32",
    "device.address.help": (
        "Um endereço exclusivo para este dispositivo dentro do túnel WireGuard."
    ),
    "device.endpoint.title": "Endpoint do servidor",
    "device.endpoint.placeholder": "por ex. 192.168.0.150:51820",
    "device.endpoint.help": (
        "O endereço através do qual o dispositivo pode aceder a este túnel WireGuard."
    ),
    "device.routing.title": "O que deve passar pela VPN?",
    "device.routing.remote": "Apenas a rede deste túnel",
    "device.routing.full": "Todo o tráfego de Internet",
    "device.routing.custom": "Definições personalizadas",
    "device.routing.default_help": (
        "A opção mais segura para aceder a dispositivos na rede VPN."
    ),
    "device.routing.remote_help": (
        "Apenas o tráfego para a rede indicada passará pela VPN."
    ),
    "device.routing.full_help": (
        "Todo o tráfego IPv4 e IPv6 do dispositivo será encaminhado pela VPN."
    ),
    "device.routing.custom_help": (
        "Pode introduzir várias redes separadas por vírgulas."
    ),
    "device.allowed.title": "Redes disponíveis através da VPN",
    "device.allowed.placeholder": "por ex. 10.99.0.0/24",
    "device.allowed.help": (
        "Introduza uma ou mais redes separadas por vírgulas."
    ),
    "device.dns.title": "DNS",
    "device.dns.system": "Não alterar o DNS",
    "device.dns.custom": "DNS personalizado",
    "device.dns_server.title": "Servidor DNS",
    "device.dns_server.placeholder": "por ex. 1.1.1.1",
    "device.dns_server.help": (
        "DNS opcional utilizado durante a ligação através deste túnel."
    ),
    "device.keepalive.title": "Manter a ligação ativa atrás de NAT",
    "device.keepalive.help": (
        "Recomendado para iPhone, iPad, portáteis e dispositivos móveis. Valor: 25 s."
    ),
    "device.cancel": "Cancelar",
    "device.create": "Criar dispositivo",
    "device.validation.name_missing": "Introduza um nome para o dispositivo.",
    "device.validation.address_missing": "Introduza o endereço VPN do dispositivo.",
    "device.validation.address_invalid": "O endereço do dispositivo é inválido.",
    "device.validation.endpoint_missing": "Introduza o endpoint do servidor.",
    "device.validation.endpoint_port": "O endpoint deve incluir uma porta.",
    "device.validation.network_missing": "Introduza uma rede disponível através da VPN.",
    "device.validation.dns_missing": "Introduza o endereço do servidor DNS.",
    "device.status.ready": "A configuração do dispositivo está pronta.",

    "global.refreshing": "A atualizar…",
    "global.read_error": "Erro ao ler o WireGuard",
    "global.active_tunnels.one": "{count} túnel ativo",
    "global.active_tunnels.other": "{count} túneis ativos",

    "peer.active_empty": "O túnel está ativo, mas não devolveu nenhum peer.",
    "peer.count.one": "{count} peer",
    "peer.count.other": "{count} peers",
    "peer.no_tunnel_selected": "Nenhum túnel selecionado.",
})

STRINGS.update({
    "config_editor.window_title": "Editar configuração — {tunnel}",
    "config_editor.title": "Configuração: {tunnel}",
    "config_editor.description": (
        "Está a editar diretamente o ficheiro de configuração do WireGuard. "
        "As chaves privadas estão visíveis nesta janela."
    ),
    "config_editor.checking": "A verificar a configuração…",
    "config_editor.validate": "Verificar",
    "config_editor.cancel": "Cancelar",
    "config_editor.save": "Guardar",

    "config_editor.unsaved": "Alterações não guardadas",
    "config_editor.changed": (
        "A configuração foi alterada — execute a verificação."
    ),
    "config_editor.more": " (+{count} adicionais)",

    "config_editor.valid_warning": (
        "A configuração é válida. Aviso: {message}{suffix}"
    ),
    "config_editor.valid": "A configuração é válida.",

    "config_editor.invalid_title": "Configuração inválida",
    "config_editor.invalid_body": (
        "A configuração contém erros. "
        "Corrija-os antes de guardar."
    ),

    "config_editor.discard_title": "Alterações não guardadas",
    "config_editor.discard_body": (
        "A configuração contém alterações não guardadas.\n\n"
        "Tem a certeza de que pretende descartá-las?"
    ),
    "config_editor.discard": "Descartar",
    "config_editor.keep_editing": "Cancelar",
})

STRINGS.update({
    "qr.window_title": "Configuração WireGuard",
    "qr.heading": "Leia o código na aplicação WireGuard",
    "qr.help": (
        "No iPad ou iPhone, abra o WireGuard, escolha "
        "«Add a Tunnel» → «Create from QR Code» e leia o código."
    ),
    "qr.warning": (
        "Este código contém a chave privada da configuração. "
        "Trate-a como uma palavra-passe."
    ),
    "qr.done": "Concluído",
})

STRINGS.update({
    "peer_card.show_qr": "Mostrar QR",
    "peer_card.export": 'Exportar configuração',
    "peer_card.edit_peer": 'Edit peer',
    "peer_card.copy_public_key": 'Copy PublicKey',
    "peer_card.edit_peer_description": 'Edit the WireGuard parameters for this peer.',
    "peer_card.peer_not_found": "Peer was not found in the tunnel configuration.",
    "peer_card.revoke": 'Revogar acesso',
    "peer_card.revoke_confirm": 'Revogar o acesso de “{name}”?',
    "peer_card.rename": 'Mudar nome',
    "peer_card.rename_prompt": 'Novo nome do dispositivo:',
    "peer_card.endpoint": "ENDPOINT",
    "peer_card.allowed_ips": "IPS PERMITIDOS",
    "peer_card.public_key": "CHAVE PÚBLICA",
    "peer_card.handshake": "HANDSHAKE",

    "peer_card.no_handshake": "Sem handshake",
    "peer_card.connected": "LIGADO",
    "peer_card.inactive": "INATIVO",
    "peer_card.revoked": 'ACESSO REVOGADO',
    "peer_card.status_no_handshake": "SEM HANDSHAKE",
    "peer_card.tunnel_disconnected": 'TÚNEL DESLIGADO',

    "peer_card.seconds_ago": "há {count} s",
    "peer_card.minutes_ago": "há {count} min",
    "peer_card.hours_ago": "há {count} h",
    "peer_card.days_ago": "há {count} d",

    "peer_card.rx": "RX",
    "peer_card.tx": "TX",
})

STRINGS.update({
    "editor.no_changes_title": "Sem alterações",
    "editor.no_changes_body": "A configuração não foi alterada.",

    "editor.active_title": "Túnel ativo",
    "editor.active_text": "O túnel «{tunnel}» está ativo.",
    "editor.active_info": (
        "O túnel tem de ser reiniciado para que as alterações "
        "à configuração tenham efeito."
    ),
    "editor.save_only": "Guardar sem reiniciar",
    "editor.save_restart": "Guardar e reiniciar",
    "editor.cancel": "Cancelar",

    "editor.restart_success_title": "Túnel reiniciado",
    "editor.restart_success_body": (
        "A configuração foi guardada e o túnel reiniciado."
    ),
    "editor.previous_backup": (
        "\n\nCópia de segurança da configuração anterior:\n{path}"
    ),

    "editor.restart_failed_title": "Falha ao reiniciar o túnel",
    "editor.restart_failed_body": (
        "A configuração foi guardada, mas não foi possível reiniciar o túnel."
    ),
    "editor.restore_previous": "Restaurar configuração anterior",
    "editor.close": "Fechar",

    "editor.restore_failed_title": "Não foi possível restaurar a configuração",

    "editor.restored_title": "Configuração restaurada",
    "editor.restored_body": "A configuração anterior foi restaurada.",
    "editor.recovery_backup": (
        "\n\nTambém foi criada uma cópia de segurança da configuração "
        "que acabou de ser revertida:\n{path}"
    ),
    "editor.retry_restart": (
        "\n\nPretende tentar reiniciar o túnel novamente?"
    ),

    "editor.still_down_title": "O túnel continua indisponível",
    "editor.still_down_body": (
        "A configuração anterior foi restaurada, mas o túnel "
        "continua sem conseguir reiniciar.\n\n{error}"
    ),
    "editor.restored_restarted_body": (
        "A configuração anterior foi restaurada e o túnel reiniciado."
    ),

    "editor.saved_title": "Configuração guardada",
    "editor.saved_body": "A configuração foi guardada.",
    "editor.backup_created": "\n\nCópia de segurança criada:\n{path}",
    "editor.restart_pending": (
        "\n\nO túnel continua a utilizar a configuração anterior. "
        "As alterações terão efeito depois de ser reiniciado."
    ),
})

STRINGS.update({
    "tunnel.disconnected_status": "○ DESLIGADO",
    "metric.handshake_title": "Handshake",
    "metric.handshake_description": "Última atividade dos peers",
    "peer.section_title": "PEERS",
    "peer.connect_button": "Ligar",
    "peer.zero": "0 peers",

    "context.undo": "Desfazer",
    "context.redo": "Refazer",
    "context.cut": "Cortar",
    "context.copy": "Copiar",
    "context.paste": "Colar",
    "context.delete": "Eliminar",
    "context.select_all": "Selecionar tudo",
})

STRINGS.update({
    "actions.name_empty": "O nome do túnel não pode estar vazio.",
    "actions.name_invalid": (
        "Nome de túnel inválido.\n\n"
        "Apenas são permitidas letras, números e os seguintes caracteres: _ . -\n"
        "Comprimento máximo: 15 caracteres."
    ),
    "actions.name_exists": "O túnel «{name}» já existe.",

    "actions.created_title": "Túnel criado",
    "actions.created_body": "O túnel «{name}» foi criado.",

    "actions.device_add_failed_title": "Não foi possível adicionar o dispositivo",

    "actions.delete_title": "Eliminar túnel",
    "actions.delete_active_body": (
        "Não é possível eliminar um túnel ativo.\n\n"
        "Desligue-o primeiro."
    ),
    "actions.delete_confirm_body": (
        "Tem a certeza de que pretende eliminar o túnel «{tunnel}»?\n\n"
        "O ficheiro de configuração será removido de /etc/wireguard."
    ),

    "actions.deleted_title": "Túnel eliminado",
    "actions.deleted_body": "O túnel «{tunnel}» foi eliminado.",
})

STRINGS.update({
    'validation.tunnel_name': 'O nome do túnel só pode conter letras, números, pontos, sublinhados e hífenes e deve ter entre 1 e 15 caracteres.',
    'validation.interface_private_key_missing': 'Falta a chave privada da interface.',
    'validation.interface_private_key_invalid': 'A chave privada não é uma chave WireGuard Base64 válida de 32 bytes.',
    'validation.interface_address_missing': 'A interface não tem nenhum endereço IP configurado.',
    'validation.interface_address_invalid': 'Endereço de interface inválido: {address}',
    'validation.interface_dns_invalid': 'Servidor DNS inválido: {dns}',
    'validation.interface_listen_port': 'ListenPort deve ser um número entre 1 e 65535.',
    'validation.interface_mtu': 'MTU deve ser um número entre 576 e 65535.',
    'validation.peer_public_key_missing': 'Peer {peer}: falta a chave pública.',
    'validation.peer_public_key_invalid': 'Peer {peer}: a chave pública tem um formato inválido.',
    'validation.peer_preshared_key_invalid': 'Peer {peer}: PresharedKey tem um formato inválido.',
    'validation.peer_allowed_missing': 'Peer {peer}: falta AllowedIPs.',
    'validation.peer_allowed_invalid': 'Peer {peer}: AllowedIPs inválido: {value}',
    'validation.peer_endpoint_invalid': 'Peer {peer}: o endpoint deve ter o formato host:port ou [IPv6]:port.',
    'validation.peer_keepalive_invalid': 'Peer {peer}: PersistentKeepalive deve ser um número entre 0 e 65535.',
    'parser.interface_duplicate': 'A configuração só pode conter uma secção [Interface].',
    'parser.interface_before_peer': 'A secção [Interface] deve aparecer antes das secções [Peer].',
    'parser.peer_before_interface': 'Uma secção [Peer] não pode aparecer antes da secção [Interface].',
    'parser.unknown_section': 'Secção desconhecida [{section}].',
    'parser.option_outside_section': 'A opção encontra-se fora de uma secção.',
    'parser.interface_missing': 'Falta a secção obrigatória [Interface].',
    'parser.section_header_invalid': 'Cabeçalho de secção inválido.',
    'parser.section_name_empty': 'O nome da secção está vazio.',
    'parser.option_expected': 'Era esperada uma opção no formato Chave = Valor.',
    'parser.option_name_empty': 'O nome da opção está vazio.',
    'parser.line_error': 'Linha {line}: {message}',
})

STRINGS.update({
    'backend.invalid_tunnel_name': 'Nome de túnel inválido.',
    'backend.timeout': 'A autorização ou operação excedeu o tempo limite.',
    'backend.pkexec_missing': 'O programa pkexec não foi encontrado.',
    'backend.authorization_cancelled': 'A autorização foi cancelada.',
    'backend.authorization_failed': 'A autorização falhou.',
    'backend.helper_no_response': 'O helper não devolveu uma resposta.',
    'backend.helper_invalid_json': 'O helper devolveu uma resposta inválida.',
    'backend.helper_invalid_format': 'O helper devolveu uma resposta num formato inválido.',
    'backend.operation_failed': 'A operação falhou.',
    'backend.invalid_tunnel_list': 'O helper devolveu uma lista de túneis inválida.',
    'backend.invalid_snapshot': 'O helper devolveu um snapshot inválido.',
    'backend.config_missing': 'O helper não devolveu o conteúdo da configuração.',
    'backend.private_key_generate_failed': 'Não foi possível gerar a chave privada WireGuard.',
    'backend.genkey_failed': 'O comando wg genkey falhou.',
    'backend.genkey_empty': 'wg genkey devolveu uma chave vazia.',
    'backend.private_key_empty': 'A chave privada não pode estar vazia.',
    'backend.public_key_generate_failed': 'Não foi possível derivar a chave pública.',
    'backend.pubkey_failed': 'O comando wg pubkey falhou.',
    'backend.pubkey_empty': 'wg pubkey devolveu uma chave vazia.',
    'backend.config_empty': 'A configuração não pode estar vazia.',
    'backend.config_nul': 'A configuração contém um carácter NUL proibido.',
    'backend.invalid_backup_name': 'Nome de ficheiro de cópia de segurança inválido.',
    'client_store.client_exists': 'O cliente «{name}» já está guardado.',
    'provisioning.server_private_key_missing': 'A configuração do servidor não contém PrivateKey.',
    'serializer.unsupported_line_type': 'Tipo de linha não suportado: {kind}',
    'error.with_detail': '{message}\n\nDetalhes: {detail}',
})
