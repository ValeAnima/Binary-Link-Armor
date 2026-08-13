STRINGS = {
    "language.name": "Български",

    "app.subtitle": "Сигурно управление на тунели",
    "app.checking": "Проверка…",
    "global.no_active_tunnels": "○ Няма активни тунели",

    "sidebar.tunnels": "ТУНЕЛИ",
    "sidebar.add_tunnel": "+ Добавяне на тунел",
    "sidebar.refresh": "Обновяване",

    "tunnel.active": "● ИНТЕРФЕЙСЪТ Е АКТИВЕН",
    "tunnel.active_description": "WireGuard интерфейсът е активен.",
    "tunnel.disconnected": "○ ИЗКЛЮЧЕН",
    "tunnel.disconnected_description": "Тунелът в момента е изключен.",
    "tunnel.select": "Изберете тунел",
    "tunnel.select_help": "Изберете тунел от списъка вляво.",
    "tunnel.connect": "Свързване",
    "tunnel.disconnect": "Изключване",
    "tunnel.card_active": "Активен",
    "tunnel.card_disconnected": "Изключен",
    "tunnel.edit": "Редактиране на конфигурацията",
    "tunnel.delete": "Изтриване на тунела",

    "metric.address_title": "Адрес",
    "metric.handshake_title": "Handshake",
    "metric.rx_title": "Получено",
    "metric.tx_title": "Изпратено",

    "metric.address": "Адрес на интерфейса",
    "metric.handshake": "Последна активност на peer-ите",
    "metric.rx": "Получени данни",
    "metric.tx": "Изпратени данни",

    "peer.heading": "PEERS",
    "peer.add_device": "+ Добавяне на устройство",
    "peer.connect_hint": (
        "Свържете тунела, за да видите информация за peer-ите."
    ),
}

STRINGS.update({
    "add_tunnel.title": "Добавяне на тунел",
    "add_tunnel.prompt": "Име на новия тунел:",
    "add_tunnel.ok": "OK",
    "add_tunnel.cancel": "Отказ",

    "wizard.window_title": "Нов тунел — {name}",
    "wizard.title": "Настройване на нов тунел",
    "wizard.description": (
        "Въведете основната информация. Binary Link Armor ще подготви "
        "WireGuard конфигурацията вместо вас."
    ),

    "wizard.interface.title": "Това устройство",
    "wizard.interface.help": (
        "Това е адресът, който устройството ще използва във VPN. "
        "Обикновено се получава от VPN администратора или от конфигурацията на сървъра."
    ),
    "wizard.address.title": "VPN адрес на това устройство",
    "wizard.address.placeholder": "напр. 10.10.0.2/24",
    "wizard.address.help": (
        "Това не е адресът на VPN сървъра. Това е частният адрес, "
        "зададен на устройството в тунела."
    ),

    "wizard.dns_mode.title": "Кой DNS да се използва?",
    "wizard.dns_mode.system": "Използване на системния DNS",
    "wizard.dns_mode.custom": "Използване на собствен DNS",
    "wizard.dns_mode.system_help": (
        "Най-простият избор. Системата ще запази текущите DNS настройки."
    ),
    "wizard.dns_mode.custom_help": (
        "Тунелът ще използва зададения от вас DNS сървър."
    ),
    "wizard.dns.title": "Собствен DNS сървър",
    "wizard.dns.placeholder": "напр. 1.1.1.1",
    "wizard.dns.help": (
        "Въведете адреса на DNS сървъра, който да се използва при активен тунел."
    ),

    "wizard.peer.title": "Отдалечена страна",
    "wizard.peer.help": (
        "Това е WireGuard сървърът или друго устройство, с което искате "
        "да установите връзка."
    ),
    "wizard.public_key.title": "Публичен ключ на сървъра / отдалеченото устройство",
    "wizard.public_key.placeholder": "поставете 44-знаковия WireGuard ключ",
    "wizard.public_key.help": (
        "Необходим ви е публичният ключ на устройството, към което искате да се свържете. "
        "Обикновено се получава от VPN администратора или от конфигурацията на сървъра."
    ),
    "wizard.endpoint.title": "Адрес на сървъра",
    "wizard.endpoint.placeholder": "напр. vpn.example.com:51820",
    "wizard.endpoint.help": (
        "Въведете името на хоста или IP адреса на сървъра и WireGuard порта."
    ),

    "wizard.routing.title": "Какво да преминава през VPN?",
    "wizard.routing.remote": "Само избраната мрежа",
    "wizard.routing.full": "Целият интернет трафик",
    "wizard.routing.custom": "Потребителски настройки",
    "wizard.routing.remote_help": (
        "Най-често използваната опция. Интернет работи нормално, а само трафикът "
        "към избраната мрежа преминава през VPN."
    ),
    "wizard.routing.full_help": (
        "Целият IPv4 и IPv6 трафик ще преминава през VPN."
    ),
    "wizard.routing.custom_help": "Режим за напреднали потребители.",

    "wizard.allowed.title": "Отдалечена мрежа",
    "wizard.allowed.placeholder": "напр. 10.10.0.0/24",
    "wizard.allowed.custom_placeholder": "напр. 10.10.0.0/24, 172.16.0.0/16",
    "wizard.allowed.help": (
        "Въведете мрежата, достъпна от другата страна на тунела."
    ),
    "wizard.allowed.custom_help": (
        "Въведете една или повече мрежи, разделени със запетаи."
    ),

    "wizard.keepalive.title": "Поддържане на връзката зад рутер/NAT",
    "wizard.keepalive.help": (
        "Препоръчва се за лаптопи, домашни мрежи и мобилни устройства. "
        "Binary Link Armor ще използва стойност 25 секунди."
    ),

    "wizard.advanced": "Разширен режим",
    "wizard.cancel": "Отказ",
    "wizard.create": "Създаване на тунел",

    "wizard.validation.public_key": (
        "Публичният ключ трябва да е валиден 44-знаков WireGuard ключ."
    ),
    "wizard.validation.endpoint": (
        "Въведете адрес с порт, напр. vpn.example.com:51820."
    ),
    "wizard.validation.allowed": (
        "Въведете валиден адрес или мрежа, напр. 10.10.0.0/24."
    ),
    "wizard.validation.keepalive": "Въведете брой секунди между 0 и 65535.",
    "wizard.validation.public_key_ok": "Публичният ключ изглежда валиден.",
    "wizard.validation.endpoint_ok": "Адресът на сървъра изглежда валиден.",
    "wizard.validation.address_missing": (
        "Въведете VPN адреса на това устройство, напр. 10.10.0.2/24."
    ),
    "wizard.validation.endpoint_missing": (
        "Въведете адреса и порта на сървъра, напр. vpn.example.com:51820."
    ),
    "wizard.validation.network_missing": (
        "Въведете мрежа, достъпна през VPN, напр. 10.10.0.0/24."
    ),
    "wizard.validation.dns_missing": (
        "Въведете адрес на DNS сървър, напр. 1.1.1.1."
    ),

    "wizard.status.errors": "Попълнете или коригирайте маркираните полета.",
    "wizard.status.warnings": (
        "Конфигурацията може да бъде създадена, но проверете предупрежденията."
    ),
    "wizard.status.ready": "Конфигурацията е готова.",

    "wizard.advanced_title": "Нов тунел — {name} — разширен режим",
})

STRINGS.update({
    "device.window_title": "Добавяне на устройство — {tunnel}",
    "device.title": "Добавяне на устройство",
    "device.description": (
        "Създайте нов peer за тунела „{tunnel}“. Binary Link Armor "
        "ще генерира ключовете и QR конфигурацията."
    ),
    "device.name.title": "Име на устройството",
    "device.name.placeholder": "напр. client-device",
    "device.name.help": (
        "Binary Link Armor ще използва това име за идентифициране на устройството."
    ),
    "device.address.title": "VPN адрес на устройството",
    "device.address.placeholder": "напр. 10.99.0.3/32",
    "device.address.help": (
        "Уникален адрес за това устройство в WireGuard тунела."
    ),
    "device.endpoint.title": "Endpoint на сървъра",
    "device.endpoint.placeholder": "напр. 192.168.0.150:51820",
    "device.endpoint.help": (
        "Адресът, на който устройството може да достигне този WireGuard тунел."
    ),
    "device.routing.title": "Какво да преминава през VPN?",
    "device.routing.remote": "Само мрежата на този тунел",
    "device.routing.full": "Целият интернет трафик",
    "device.routing.custom": "Потребителски настройки",
    "device.routing.default_help": (
        "Най-безопасният вариант за достъп до устройства във VPN мрежата."
    ),
    "device.routing.remote_help": (
        "През VPN ще преминава само трафикът към посочената мрежа."
    ),
    "device.routing.full_help": (
        "Целият IPv4 и IPv6 трафик на устройството ще бъде насочен през VPN."
    ),
    "device.routing.custom_help": (
        "Можете да въведете няколко мрежи, разделени със запетаи."
    ),
    "device.allowed.title": "Мрежи, достъпни през VPN",
    "device.allowed.placeholder": "напр. 10.99.0.0/24",
    "device.allowed.help": (
        "Въведете една или повече мрежи, разделени със запетаи."
    ),
    "device.dns.title": "DNS",
    "device.dns.system": "Без промяна на DNS",
    "device.dns.custom": "Собствен DNS",
    "device.dns_server.title": "DNS сървър",
    "device.dns_server.placeholder": "напр. 1.1.1.1",
    "device.dns_server.help": (
        "Допълнителен DNS, използван при връзка през този тунел."
    ),
    "device.keepalive.title": "Поддържане на връзката зад NAT",
    "device.keepalive.help": (
        "Препоръчва се за iPhone, iPad, лаптопи и мобилни устройства. Стойност: 25 s."
    ),
    "device.cancel": "Отказ",
    "device.create": "Създаване на устройство",
    "device.validation.name_missing": "Въведете име на устройството.",
    "device.validation.address_missing": "Въведете VPN адреса на устройството.",
    "device.validation.address_invalid": "Адресът на устройството е невалиден.",
    "device.validation.endpoint_missing": "Въведете endpoint на сървъра.",
    "device.validation.endpoint_port": "Endpoint трябва да съдържа порт.",
    "device.validation.network_missing": "Въведете мрежа, достъпна през VPN.",
    "device.validation.dns_missing": "Въведете адреса на DNS сървъра.",
    "device.status.ready": "Конфигурацията на устройството е готова.",

    "global.refreshing": "Обновяване…",
    "global.read_error": "Грешка при четене на WireGuard",
    "global.active_tunnels.one": "{count} активен тунел",
    "global.active_tunnels.other": "{count} активни тунела",

    "peer.active_empty": "Тунелът е активен, но не върна peer-и.",
    "peer.count.one": "{count} peer",
    "peer.count.other": "{count} peer-а",
    "peer.no_tunnel_selected": "Няма избран тунел.",
})

STRINGS.update({
    "config_editor.window_title": "Редактиране на конфигурацията — {tunnel}",
    "config_editor.title": "Конфигурация: {tunnel}",
    "config_editor.description": (
        "Редактирате директно конфигурационния файл на WireGuard. "
        "Частните ключове са видими в този прозорец."
    ),
    "config_editor.checking": "Проверка на конфигурацията…",
    "config_editor.validate": "Провери",
    "config_editor.cancel": "Отказ",
    "config_editor.save": "Запази",

    "config_editor.unsaved": "Незапазени промени",
    "config_editor.changed": (
        "Конфигурацията е променена — стартирайте проверката."
    ),
    "config_editor.more": " (+още {count})",

    "config_editor.valid_warning": (
        "Конфигурацията е валидна. Предупреждение: {message}{suffix}"
    ),
    "config_editor.valid": "Конфигурацията е валидна.",

    "config_editor.invalid_title": "Невалидна конфигурация",
    "config_editor.invalid_body": (
        "Конфигурацията съдържа грешки. "
        "Поправете ги преди запазване."
    ),

    "config_editor.discard_title": "Незапазени промени",
    "config_editor.discard_body": (
        "Конфигурацията съдържа незапазени промени.\n\n"
        "Сигурни ли сте, че искате да ги отхвърлите?"
    ),
    "config_editor.discard": "Отхвърли",
    "config_editor.keep_editing": "Отказ",
})

STRINGS.update({
    "qr.window_title": "Конфигурация на WireGuard",
    "qr.heading": "Сканирайте кода в приложението WireGuard",
    "qr.help": (
        "На iPad или iPhone отворете WireGuard, изберете "
        "„Add a Tunnel“ → „Create from QR Code“ и сканирайте кода."
    ),
    "qr.warning": (
        "Този код съдържа частния ключ на конфигурацията. "
        "Отнасяйте се към него като към парола."
    ),
    "qr.done": "Готово",
})

STRINGS.update({
    "peer_card.show_qr": "Покажи QR",
    "peer_card.export": 'Експортиране на конфигурацията',
    "peer_card.edit_peer": 'Edit peer',
    "peer_card.copy_public_key": 'Copy PublicKey',
    "peer_card.edit_peer_description": 'Edit the WireGuard parameters for this peer.',
    "peer_card.peer_not_found": "Peer was not found in the tunnel configuration.",
    "peer_card.revoke": 'Отнемане на достъпа',
    "peer_card.revoke_confirm": 'Да бъде ли отнет достъпът на устройството „{name}“?',
    "peer_card.rename": 'Преименуване',
    "peer_card.rename_prompt": 'Ново име на устройството:',
    "peer_card.endpoint": "КРАЙНА ТОЧКА",
    "peer_card.allowed_ips": "РАЗРЕШЕНИ IP",
    "peer_card.public_key": "ПУБЛИЧЕН КЛЮЧ",
    "peer_card.handshake": "HANDSHAKE",

    "peer_card.no_handshake": "Няма handshake",
    "peer_card.connected": "СВЪРЗАН",
    "peer_card.inactive": "НЕАКТИВЕН",
    "peer_card.revoked": 'ДОСТЪПЪТ Е ОТНЕТ',
    "peer_card.status_no_handshake": "НЯМА HANDSHAKE",
    "peer_card.tunnel_disconnected": 'ТУНЕЛЪТ Е ИЗКЛЮЧЕН',

    "peer_card.seconds_ago": "преди {count} сек.",
    "peer_card.minutes_ago": "преди {count} мин.",
    "peer_card.hours_ago": "преди {count} ч.",
    "peer_card.days_ago": "преди {count} дни",

    "peer_card.rx": "RX",
    "peer_card.tx": "TX",
})

STRINGS.update({
    "editor.no_changes_title": "Няма промени",
    "editor.no_changes_body": "Конфигурацията не е променена.",

    "editor.active_title": "Активен тунел",
    "editor.active_text": "Тунелът „{tunnel}“ е активен.",
    "editor.active_info": (
        "Тунелът трябва да бъде рестартиран, за да влязат "
        "в сила промените в конфигурацията."
    ),
    "editor.save_only": "Запази без рестарт",
    "editor.save_restart": "Запази и рестартирай",
    "editor.cancel": "Отказ",

    "editor.restart_success_title": "Тунелът е рестартиран",
    "editor.restart_success_body": (
        "Конфигурацията е запазена и тунелът е рестартиран."
    ),
    "editor.previous_backup": (
        "\n\nРезервно копие на предишната конфигурация:\n{path}"
    ),

    "editor.restart_failed_title": "Рестартирането на тунела е неуспешно",
    "editor.restart_failed_body": (
        "Конфигурацията е запазена, но тунелът не можа да бъде рестартиран."
    ),
    "editor.restore_previous": "Възстанови предишната конфигурация",
    "editor.close": "Затвори",

    "editor.restore_failed_title": "Конфигурацията не можа да бъде възстановена",

    "editor.restored_title": "Конфигурацията е възстановена",
    "editor.restored_body": "Предишната конфигурация е възстановена.",
    "editor.recovery_backup": (
        "\n\nКонфигурацията, която току-що беше върната назад, "
        "също беше архивирана:\n{path}"
    ),
    "editor.retry_restart": (
        "\n\nИскате ли да опитате отново да рестартирате тунела?"
    ),

    "editor.still_down_title": "Тунелът все още не е достъпен",
    "editor.still_down_body": (
        "Предишната конфигурация е възстановена, но рестартирането "
        "на тунела отново е неуспешно.\n\n{error}"
    ),
    "editor.restored_restarted_body": (
        "Предишната конфигурация е възстановена и тунелът е рестартиран."
    ),

    "editor.saved_title": "Конфигурацията е запазена",
    "editor.saved_body": "Конфигурацията е запазена.",
    "editor.backup_created": "\n\nСъздадено резервно копие:\n{path}",
    "editor.restart_pending": (
        "\n\nТунелът все още използва предишната конфигурация. "
        "Промените ще влязат в сила след рестартиране."
    ),
})

STRINGS.update({
    "tunnel.disconnected_status": "○ ИЗКЛЮЧЕН",
    "metric.handshake_title": "Handshake",
    "metric.handshake_description": "Последна активност на peer",
    "peer.section_title": "PEERS",
    "peer.connect_button": "Свържи",
    "peer.zero": "0 peers",

    "context.undo": "Отмени",
    "context.redo": "Повтори",
    "context.cut": "Изрежи",
    "context.copy": "Копирай",
    "context.paste": "Постави",
    "context.delete": "Изтрий",
    "context.select_all": "Избери всичко",
})

STRINGS.update({
    "actions.name_empty": "Името на тунела не може да бъде празно.",
    "actions.name_invalid": (
        "Невалидно име на тунел.\n\n"
        "Разрешени са само букви, цифри и следните знаци: _ . -\n"
        "Максимална дължина: 15 знака."
    ),
    "actions.name_exists": "Тунелът „{name}“ вече съществува.",

    "actions.created_title": "Тунелът е създаден",
    "actions.created_body": "Тунелът „{name}“ е създаден.",

    "actions.device_add_failed_title": "Устройството не можа да бъде добавено",

    "actions.delete_title": "Изтрий тунела",
    "actions.delete_active_body": (
        "Активен тунел не може да бъде изтрит.\n\n"
        "Първо го изключете."
    ),
    "actions.delete_confirm_body": (
        "Сигурни ли сте, че искате да изтриете тунела „{tunnel}“?\n\n"
        "Конфигурационният файл ще бъде премахнат от /etc/wireguard."
    ),

    "actions.deleted_title": "Тунелът е изтрит",
    "actions.deleted_body": "Тунелът „{tunnel}“ е изтрит.",
})

STRINGS.update({
    'validation.tunnel_name': 'Името на тунела може да съдържа само букви, цифри, точки, долни черти и тирета и трябва да е с дължина от 1 до 15 знака.',
    'validation.interface_private_key_missing': 'Липсва частният ключ на интерфейса.',
    'validation.interface_private_key_invalid': 'Частният ключ не е валиден 32-байтов WireGuard Base64 ключ.',
    'validation.interface_address_missing': 'Интерфейсът няма конфигуриран IP адрес.',
    'validation.interface_address_invalid': 'Невалиден адрес на интерфейса: {address}',
    'validation.interface_dns_invalid': 'Невалиден DNS сървър: {dns}',
    'validation.interface_listen_port': 'ListenPort трябва да бъде число от 1 до 65535.',
    'validation.interface_mtu': 'MTU трябва да бъде число от 576 до 65535.',
    'validation.peer_public_key_missing': 'Peer {peer}: липсва публичният ключ.',
    'validation.peer_public_key_invalid': 'Peer {peer}: публичният ключ е с невалиден формат.',
    'validation.peer_preshared_key_invalid': 'Peer {peer}: PresharedKey е с невалиден формат.',
    'validation.peer_allowed_missing': 'Peer {peer}: липсва AllowedIPs.',
    'validation.peer_allowed_invalid': 'Peer {peer}: невалиден AllowedIPs: {value}',
    'validation.peer_endpoint_invalid': 'Peer {peer}: endpoint трябва да бъде във формат host:port или [IPv6]:port.',
    'validation.peer_keepalive_invalid': 'Peer {peer}: PersistentKeepalive трябва да бъде число от 0 до 65535.',
    'parser.interface_duplicate': 'Конфигурацията може да съдържа само една секция [Interface].',
    'parser.interface_before_peer': 'Секцията [Interface] трябва да бъде преди секциите [Peer].',
    'parser.peer_before_interface': 'Секция [Peer] не може да бъде преди секцията [Interface].',
    'parser.unknown_section': 'Неизвестна секция [{section}].',
    'parser.option_outside_section': 'Опцията се намира извън секция.',
    'parser.interface_missing': 'Липсва задължителната секция [Interface].',
    'parser.section_header_invalid': 'Невалидна заглавна част на секция.',
    'parser.section_name_empty': 'Името на секцията е празно.',
    'parser.option_expected': 'Очакваше се опция във формат Ключ = Стойност.',
    'parser.option_name_empty': 'Името на опцията е празно.',
    'parser.line_error': 'Ред {line}: {message}',
})

STRINGS.update({
    'backend.invalid_tunnel_name': 'Невалидно име на тунела.',
    'backend.timeout': 'Удостоверяването или операцията изтече по време.',
    'backend.pkexec_missing': 'Програмата pkexec не беше намерена.',
    'backend.authorization_cancelled': 'Удостоверяването беше отменено.',
    'backend.authorization_failed': 'Удостоверяването е неуспешно.',
    'backend.helper_no_response': 'Помощната програма не върна отговор.',
    'backend.helper_invalid_json': 'Помощната програма върна невалиден отговор.',
    'backend.helper_invalid_format': 'Помощната програма върна отговор в невалиден формат.',
    'backend.operation_failed': 'Операцията е неуспешна.',
    'backend.invalid_tunnel_list': 'Помощната програма върна невалиден списък с тунели.',
    'backend.invalid_snapshot': 'Помощната програма върна невалиден snapshot.',
    'backend.config_missing': 'Помощната програма не върна съдържание на конфигурацията.',
    'backend.private_key_generate_failed': 'Неуспешно генериране на частния ключ WireGuard.',
    'backend.genkey_failed': 'Командата wg genkey е неуспешна.',
    'backend.genkey_empty': 'wg genkey върна празен ключ.',
    'backend.private_key_empty': 'Частният ключ не може да бъде празен.',
    'backend.public_key_generate_failed': 'Неуспешно извеждане на публичния ключ.',
    'backend.pubkey_failed': 'Командата wg pubkey е неуспешна.',
    'backend.pubkey_empty': 'wg pubkey върна празен ключ.',
    'backend.config_empty': 'Конфигурацията не може да бъде празна.',
    'backend.config_nul': 'Конфигурацията съдържа забранен NUL знак.',
    'backend.invalid_backup_name': 'Невалидно име на файл за резервно копие.',
    'client_store.client_exists': 'Клиентът „{name}“ вече е записан.',
    'provisioning.server_private_key_missing': 'Конфигурацията на сървъра не съдържа PrivateKey.',
    'serializer.unsupported_line_type': 'Неподдържан тип ред: {kind}',
    'error.with_detail': '{message}\n\nПодробности: {detail}',
})
