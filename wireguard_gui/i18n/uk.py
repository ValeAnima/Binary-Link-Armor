STRINGS = {
    "language.name": "Українська",

    "app.subtitle": "Безпечне керування тунелями",
    "app.checking": "Перевірка…",
    "global.no_active_tunnels": "○ Немає активних тунелів",

    "sidebar.tunnels": "ТУНЕЛІ",
    "sidebar.add_tunnel": "+ Додати тунель",
    "sidebar.refresh": "Оновити",

    "tunnel.active": "● ІНТЕРФЕЙС АКТИВНИЙ",
    "tunnel.active_description": "Інтерфейс WireGuard активний.",
    "tunnel.disconnected": "○ ВІДКЛЮЧЕНО",
    "tunnel.disconnected_description": "Тунель наразі вимкнено.",
    "tunnel.select": "Виберіть тунель",
    "tunnel.select_help": "Виберіть тунель зі списку ліворуч.",
    "tunnel.connect": "Підключити",
    "tunnel.disconnect": "Відключити",
    "tunnel.card_active": "Активний",
    "tunnel.card_disconnected": "Відключено",
    "tunnel.edit": "Редагувати конфігурацію",
    "tunnel.delete": "Видалити тунель",

    "metric.address_title": "Адреса",
    "metric.handshake_title": "Handshake",
    "metric.rx_title": "Отримано",
    "metric.tx_title": "Надіслано",

    "metric.address": "Адреса інтерфейсу",
    "metric.handshake": "Остання активність peer-ів",
    "metric.rx": "Отримані дані",
    "metric.tx": "Надіслані дані",

    "peer.heading": "PEERS",
    "peer.add_device": "+ Додати пристрій",
    "peer.connect_hint": (
        "Підключіть тунель, щоб переглянути інформацію про peer-и."
    ),
}

STRINGS.update({
    "add_tunnel.title": "Додати тунель",
    "add_tunnel.prompt": "Назва нового тунелю:",
    "add_tunnel.ok": "OK",
    "add_tunnel.cancel": "Скасувати",

    "wizard.window_title": "Новий тунель — {name}",
    "wizard.title": "Налаштувати новий тунель",
    "wizard.description": (
        "Введіть основні дані. Binary Link Armor підготує "
        "конфігурацію WireGuard для вас."
    ),

    "wizard.interface.title": "Цей пристрій",
    "wizard.interface.help": (
        "Це адреса, яку пристрій використовуватиме всередині VPN. "
        "Зазвичай її надає адміністратор VPN або її можна знайти "
        "в конфігурації сервера."
    ),
    "wizard.address.title": "VPN-адреса цього пристрою",
    "wizard.address.placeholder": "напр. 10.10.0.2/24",
    "wizard.address.help": (
        "Це не адреса VPN-сервера. Це приватна адреса, призначена "
        "цьому пристрою всередині тунелю."
    ),

    "wizard.dns_mode.title": "Який DNS використовувати?",
    "wizard.dns_mode.system": "Використовувати системний DNS",
    "wizard.dns_mode.custom": "Використовувати власний DNS",
    "wizard.dns_mode.system_help": (
        "Найпростіший варіант. Система збереже поточні налаштування DNS."
    ),
    "wizard.dns_mode.custom_help": (
        "Тунель використовуватиме вказаний вами DNS-сервер."
    ),
    "wizard.dns.title": "Власний DNS-сервер",
    "wizard.dns.placeholder": "напр. 1.1.1.1",
    "wizard.dns.help": (
        "Введіть адресу DNS-сервера, який використовуватиметься під час роботи тунелю."
    ),

    "wizard.peer.title": "Віддалена сторона",
    "wizard.peer.help": (
        "Це сервер WireGuard або інший пристрій, з яким ви хочете встановити з'єднання."
    ),
    "wizard.public_key.title": "Публічний ключ сервера / віддаленого пристрою",
    "wizard.public_key.placeholder": "вставте 44-символьний ключ WireGuard",
    "wizard.public_key.help": (
        "Вам потрібен публічний ключ пристрою, до якого ви хочете підключитися. "
        "Зазвичай його надає адміністратор VPN або він міститься в конфігурації сервера."
    ),
    "wizard.endpoint.title": "Адреса сервера",
    "wizard.endpoint.placeholder": "напр. vpn.example.com:51820",
    "wizard.endpoint.help": (
        "Введіть ім'я хоста або IP-адресу сервера та порт WireGuard."
    ),

    "wizard.routing.title": "Що має проходити через VPN?",
    "wizard.routing.remote": "Лише вибрана мережа",
    "wizard.routing.full": "Увесь інтернет-трафік",
    "wizard.routing.custom": "Власні налаштування",
    "wizard.routing.remote_help": (
        "Найпоширеніший варіант. Інтернет працює звичайно, а через VPN "
        "проходить лише трафік до вибраної мережі."
    ),
    "wizard.routing.full_help": (
        "Увесь трафік IPv4 та IPv6 буде спрямовано через VPN."
    ),
    "wizard.routing.custom_help": "Режим для досвідчених користувачів.",

    "wizard.allowed.title": "Віддалена мережа",
    "wizard.allowed.placeholder": "напр. 10.10.0.0/24",
    "wizard.allowed.custom_placeholder": "напр. 10.10.0.0/24, 172.16.0.0/16",
    "wizard.allowed.help": (
        "Введіть мережу, доступну на іншому боці тунелю."
    ),
    "wizard.allowed.custom_help": (
        "Введіть одну або кілька мереж, розділених комами."
    ),

    "wizard.keepalive.title": "Підтримувати з'єднання за маршрутизатором/NAT",
    "wizard.keepalive.help": (
        "Рекомендовано для ноутбуків, домашніх мереж і мобільних пристроїв. "
        "Binary Link Armor використовуватиме значення 25 секунд."
    ),

    "wizard.advanced": "Розширений режим",
    "wizard.cancel": "Скасувати",
    "wizard.create": "Створити тунель",

    "wizard.validation.public_key": (
        "Публічний ключ має бути коректним 44-символьним ключем WireGuard."
    ),
    "wizard.validation.endpoint": (
        "Введіть адресу з портом, напр. vpn.example.com:51820."
    ),
    "wizard.validation.allowed": (
        "Введіть коректну адресу або мережу, напр. 10.10.0.0/24."
    ),
    "wizard.validation.keepalive": "Введіть кількість секунд від 0 до 65535.",
    "wizard.validation.public_key_ok": "Публічний ключ виглядає коректним.",
    "wizard.validation.endpoint_ok": "Адреса сервера виглядає коректною.",
    "wizard.validation.address_missing": (
        "Введіть VPN-адресу цього пристрою, напр. 10.10.0.2/24."
    ),
    "wizard.validation.endpoint_missing": (
        "Введіть адресу сервера та порт, напр. vpn.example.com:51820."
    ),
    "wizard.validation.network_missing": (
        "Введіть мережу, доступну через VPN, напр. 10.10.0.0/24."
    ),
    "wizard.validation.dns_missing": (
        "Введіть адресу DNS-сервера, напр. 1.1.1.1."
    ),

    "wizard.status.errors": "Заповніть або виправте позначені поля.",
    "wizard.status.warnings": (
        "Конфігурацію можна створити, але перевірте попередження."
    ),
    "wizard.status.ready": "Конфігурація готова.",

    "wizard.advanced_title": "Новий тунель — {name} — розширений режим",
})

STRINGS.update({
    "device.window_title": "Додати пристрій — {tunnel}",
    "device.title": "Додати пристрій",
    "device.description": (
        "Створіть нового peer для тунелю «{tunnel}». Binary Link Armor "
        "згенерує ключі та QR-конфігурацію."
    ),
    "device.name.title": "Назва пристрою",
    "device.name.placeholder": "напр. client-device",
    "device.name.help": (
        "Binary Link Armor використовуватиме цю назву для ідентифікації пристрою."
    ),
    "device.address.title": "VPN-адреса пристрою",
    "device.address.placeholder": "напр. 10.99.0.3/32",
    "device.address.help": (
        "Унікальна адреса цього пристрою всередині тунелю WireGuard."
    ),
    "device.endpoint.title": "Endpoint сервера",
    "device.endpoint.placeholder": "напр. 192.168.0.150:51820",
    "device.endpoint.help": (
        "Адреса, за якою пристрій може досягти цього тунелю WireGuard."
    ),
    "device.routing.title": "Що має проходити через VPN?",
    "device.routing.remote": "Лише мережа цього тунелю",
    "device.routing.full": "Увесь інтернет-трафік",
    "device.routing.custom": "Власні налаштування",
    "device.routing.default_help": (
        "Найбезпечніший варіант для доступу до пристроїв у мережі VPN."
    ),
    "device.routing.remote_help": (
        "Через VPN проходитиме лише трафік до вказаної мережі."
    ),
    "device.routing.full_help": (
        "Увесь IPv4 та IPv6 трафік пристрою буде спрямовано через VPN."
    ),
    "device.routing.custom_help": (
        "Можна вказати кілька мереж, розділених комами."
    ),
    "device.allowed.title": "Мережі, доступні через VPN",
    "device.allowed.placeholder": "напр. 10.99.0.0/24",
    "device.allowed.help": (
        "Введіть одну або кілька мереж, розділених комами."
    ),
    "device.dns.title": "DNS",
    "device.dns.system": "Не змінювати DNS",
    "device.dns.custom": "Власний DNS",
    "device.dns_server.title": "DNS-сервер",
    "device.dns_server.placeholder": "напр. 1.1.1.1",
    "device.dns_server.help": (
        "Необов'язковий DNS, що використовується при підключенні через цей тунель."
    ),
    "device.keepalive.title": "Підтримувати з'єднання за NAT",
    "device.keepalive.help": (
        "Рекомендовано для iPhone, iPad, ноутбуків і мобільних пристроїв. Значення: 25 s."
    ),
    "device.cancel": "Скасувати",
    "device.create": "Створити пристрій",
    "device.validation.name_missing": "Введіть назву пристрою.",
    "device.validation.address_missing": "Введіть VPN-адресу пристрою.",
    "device.validation.address_invalid": "Адреса пристрою некоректна.",
    "device.validation.endpoint_missing": "Введіть endpoint сервера.",
    "device.validation.endpoint_port": "Endpoint має містити порт.",
    "device.validation.network_missing": "Введіть мережу, доступну через VPN.",
    "device.validation.dns_missing": "Введіть адресу DNS-сервера.",
    "device.status.ready": "Конфігурація пристрою готова.",

    "global.refreshing": "Оновлення…",
    "global.read_error": "Помилка читання WireGuard",
    "global.active_tunnels.one": "{count} активний тунель",
    "global.active_tunnels.other": "{count} активних тунелів",

    "peer.active_empty": "Тунель активний, але не повернув жодного peer.",
    "peer.count.one": "{count} peer",
    "peer.count.other": "{count} peer",
    "peer.no_tunnel_selected": "Тунель не вибрано.",
})

STRINGS.update({
    "config_editor.window_title": "Редагувати конфігурацію — {tunnel}",
    "config_editor.title": "Конфігурація: {tunnel}",
    "config_editor.description": (
        "Ви безпосередньо редагуєте файл конфігурації WireGuard. "
        "Приватні ключі видимі в цьому вікні."
    ),
    "config_editor.checking": "Перевірка конфігурації…",
    "config_editor.validate": "Перевірити",
    "config_editor.cancel": "Скасувати",
    "config_editor.save": "Зберегти",

    "config_editor.unsaved": "Незбережені зміни",
    "config_editor.changed": (
        "Конфігурацію змінено — запустіть перевірку."
    ),
    "config_editor.more": " (+ще {count})",

    "config_editor.valid_warning": (
        "Конфігурація коректна. Попередження: {message}{suffix}"
    ),
    "config_editor.valid": "Конфігурація коректна.",

    "config_editor.invalid_title": "Некоректна конфігурація",
    "config_editor.invalid_body": (
        "Конфігурація містить помилки. "
        "Виправте їх перед збереженням."
    ),

    "config_editor.discard_title": "Незбережені зміни",
    "config_editor.discard_body": (
        "Конфігурація містить незбережені зміни.\n\n"
        "Ви впевнені, що хочете їх відкинути?"
    ),
    "config_editor.discard": "Відкинути",
    "config_editor.keep_editing": "Скасувати",
})

STRINGS.update({
    "qr.window_title": "Конфігурація WireGuard",
    "qr.heading": "Відскануйте код у застосунку WireGuard",
    "qr.help": (
        "На iPad або iPhone відкрийте WireGuard, виберіть "
        "«Add a Tunnel» → «Create from QR Code» і відскануйте код."
    ),
    "qr.warning": (
        "Цей код містить приватний ключ конфігурації. "
        "Ставтеся до нього як до пароля."
    ),
    "qr.done": "Готово",
})

STRINGS.update({
    "peer_card.show_qr": "Показати QR",
    "peer_card.export": 'Експортувати конфігурацію',
    "peer_card.edit_peer": 'Edit peer',
    "peer_card.copy_public_key": 'Copy PublicKey',
    "peer_card.edit_peer_description": 'Edit the WireGuard parameters for this peer.',
    "peer_card.peer_not_found": "Peer was not found in the tunnel configuration.",
    "peer_card.revoke": 'Відкликати доступ',
    "peer_card.revoke_confirm": 'Відкликати доступ для «{name}»?',
    "peer_card.rename": 'Перейменувати',
    "peer_card.rename_prompt": 'Нова назва пристрою:',
    "peer_card.endpoint": "КІНЦЕВА ТОЧКА",
    "peer_card.allowed_ips": "ДОЗВОЛЕНІ IP",
    "peer_card.public_key": "ПУБЛІЧНИЙ КЛЮЧ",
    "peer_card.handshake": "HANDSHAKE",

    "peer_card.no_handshake": "Немає handshake",
    "peer_card.connected": "ПІДКЛЮЧЕНО",
    "peer_card.inactive": "НЕАКТИВНО",
    "peer_card.revoked": 'ДОСТУП ВІДКЛИКАНО',
    "peer_card.status_no_handshake": "НЕМАЄ HANDSHAKE",
    "peer_card.tunnel_disconnected": 'ТУНЕЛЬ ВІДКЛЮЧЕНО',

    "peer_card.seconds_ago": "{count} с тому",
    "peer_card.minutes_ago": "{count} хв тому",
    "peer_card.hours_ago": "{count} год тому",
    "peer_card.days_ago": "{count} дн тому",

    "peer_card.rx": "RX",
    "peer_card.tx": "TX",
})

STRINGS.update({
    "editor.no_changes_title": "Немає змін",
    "editor.no_changes_body": "Конфігурацію не було змінено.",

    "editor.active_title": "Активний тунель",
    "editor.active_text": "Тунель «{tunnel}» активний.",
    "editor.active_info": (
        "Тунель потрібно перезапустити, щоб зміни конфігурації "
        "набули чинності."
    ),
    "editor.save_only": "Зберегти без перезапуску",
    "editor.save_restart": "Зберегти й перезапустити",
    "editor.cancel": "Скасувати",

    "editor.restart_success_title": "Тунель перезапущено",
    "editor.restart_success_body": (
        "Конфігурацію збережено, а тунель перезапущено."
    ),
    "editor.previous_backup": (
        "\n\nРезервна копія попередньої конфігурації:\n{path}"
    ),

    "editor.restart_failed_title": "Не вдалося перезапустити тунель",
    "editor.restart_failed_body": (
        "Конфігурацію збережено, але тунель не вдалося перезапустити."
    ),
    "editor.restore_previous": "Відновити попередню конфігурацію",
    "editor.close": "Закрити",

    "editor.restore_failed_title": "Не вдалося відновити конфігурацію",

    "editor.restored_title": "Конфігурацію відновлено",
    "editor.restored_body": "Попередню конфігурацію відновлено.",
    "editor.recovery_backup": (
        "\n\nДля конфігурації, яку щойно було скасовано, також створено "
        "резервну копію:\n{path}"
    ),
    "editor.retry_restart": (
        "\n\nСпробувати ще раз перезапустити тунель?"
    ),

    "editor.still_down_title": "Тунель усе ще недоступний",
    "editor.still_down_body": (
        "Попередню конфігурацію відновлено, але тунель усе ще "
        "не вдалося перезапустити.\n\n{error}"
    ),
    "editor.restored_restarted_body": (
        "Попередню конфігурацію відновлено, а тунель перезапущено."
    ),

    "editor.saved_title": "Конфігурацію збережено",
    "editor.saved_body": "Конфігурацію збережено.",
    "editor.backup_created": "\n\nСтворено резервну копію:\n{path}",
    "editor.restart_pending": (
        "\n\nТунель усе ще працює з попередньою конфігурацією. "
        "Зміни набудуть чинності після перезапуску."
    ),
})

STRINGS.update({
    "tunnel.disconnected_status": "○ ВІДКЛЮЧЕНО",
    "metric.handshake_title": "Handshake",
    "metric.handshake_description": "Остання активність peer",
    "peer.section_title": "PEERS",
    "peer.connect_button": "Підключити",
    "peer.zero": "0 peers",

    "context.undo": "Скасувати",
    "context.redo": "Повторити",
    "context.cut": "Вирізати",
    "context.copy": "Копіювати",
    "context.paste": "Вставити",
    "context.delete": "Видалити",
    "context.select_all": "Вибрати все",
})

STRINGS.update({
    "actions.name_empty": "Ім’я тунелю не може бути порожнім.",
    "actions.name_invalid": (
        "Некоректне ім’я тунелю.\n\n"
        "Дозволені лише літери, цифри та такі символи: _ . -\n"
        "Максимальна довжина: 15 символів."
    ),
    "actions.name_exists": "Тунель «{name}» уже існує.",

    "actions.created_title": "Тунель створено",
    "actions.created_body": "Тунель «{name}» створено.",

    "actions.device_add_failed_title": "Не вдалося додати пристрій",

    "actions.delete_title": "Видалити тунель",
    "actions.delete_active_body": (
        "Активний тунель не можна видалити.\n\n"
        "Спочатку відключіть його."
    ),
    "actions.delete_confirm_body": (
        "Ви впевнені, що хочете видалити тунель «{tunnel}»?\n\n"
        "Файл конфігурації буде видалено з /etc/wireguard."
    ),

    "actions.deleted_title": "Тунель видалено",
    "actions.deleted_body": "Тунель «{tunnel}» видалено.",
})

STRINGS.update({
    'validation.tunnel_name': 'Ім’я тунелю може містити лише літери, цифри, крапки, символи підкреслення та дефіси й повинно мати від 1 до 15 символів.',
    'validation.interface_private_key_missing': 'Відсутній приватний ключ інтерфейсу.',
    'validation.interface_private_key_invalid': 'Приватний ключ не є коректним 32-байтовим ключем WireGuard Base64.',
    'validation.interface_address_missing': 'Для інтерфейсу не налаштовано IP-адресу.',
    'validation.interface_address_invalid': 'Некоректна адреса інтерфейсу: {address}',
    'validation.interface_dns_invalid': 'Некоректний DNS-сервер: {dns}',
    'validation.interface_listen_port': 'ListenPort має бути числом від 1 до 65535.',
    'validation.interface_mtu': 'MTU має бути числом від 576 до 65535.',
    'validation.peer_public_key_missing': 'Peer {peer}: відсутній публічний ключ.',
    'validation.peer_public_key_invalid': 'Peer {peer}: публічний ключ має некоректний формат.',
    'validation.peer_preshared_key_invalid': 'Peer {peer}: PresharedKey має некоректний формат.',
    'validation.peer_allowed_missing': 'Peer {peer}: відсутній AllowedIPs.',
    'validation.peer_allowed_invalid': 'Peer {peer}: некоректний AllowedIPs: {value}',
    'validation.peer_endpoint_invalid': 'Peer {peer}: endpoint має мати формат host:port або [IPv6]:port.',
    'validation.peer_keepalive_invalid': 'Peer {peer}: PersistentKeepalive має бути числом від 0 до 65535.',
    'parser.interface_duplicate': 'Конфігурація може містити лише одну секцію [Interface].',
    'parser.interface_before_peer': 'Секція [Interface] має бути перед секціями [Peer].',
    'parser.peer_before_interface': 'Секція [Peer] не може бути перед секцією [Interface].',
    'parser.unknown_section': 'Невідома секція [{section}].',
    'parser.option_outside_section': 'Параметр знаходиться поза секцією.',
    'parser.interface_missing': 'Відсутня обов’язкова секція [Interface].',
    'parser.section_header_invalid': 'Некоректний заголовок секції.',
    'parser.section_name_empty': 'Назва секції порожня.',
    'parser.option_expected': 'Очікувався параметр у форматі Ключ = Значення.',
    'parser.option_name_empty': 'Назва параметра порожня.',
    'parser.line_error': 'Рядок {line}: {message}',
})

STRINGS.update({
    'backend.invalid_tunnel_name': 'Некоректна назва тунелю.',
    'backend.timeout': 'Авторизація або операція перевищила час очікування.',
    'backend.pkexec_missing': 'Програму pkexec не знайдено.',
    'backend.authorization_cancelled': 'Авторизацію скасовано.',
    'backend.authorization_failed': 'Авторизація не вдалася.',
    'backend.helper_no_response': 'Допоміжна програма не повернула відповіді.',
    'backend.helper_invalid_json': 'Допоміжна програма повернула некоректну відповідь.',
    'backend.helper_invalid_format': 'Допоміжна програма повернула відповідь у некоректному форматі.',
    'backend.operation_failed': 'Операція не вдалася.',
    'backend.invalid_tunnel_list': 'Допоміжна програма повернула некоректний список тунелів.',
    'backend.invalid_snapshot': 'Допоміжна програма повернула некоректний snapshot.',
    'backend.config_missing': 'Допоміжна програма не повернула вміст конфігурації.',
    'backend.private_key_generate_failed': 'Не вдалося створити приватний ключ WireGuard.',
    'backend.genkey_failed': 'Команда wg genkey завершилася помилкою.',
    'backend.genkey_empty': 'wg genkey повернув порожній ключ.',
    'backend.private_key_empty': 'Приватний ключ не може бути порожнім.',
    'backend.public_key_generate_failed': 'Не вдалося отримати публічний ключ.',
    'backend.pubkey_failed': 'Команда wg pubkey завершилася помилкою.',
    'backend.pubkey_empty': 'wg pubkey повернув порожній ключ.',
    'backend.config_empty': 'Конфігурація не може бути порожньою.',
    'backend.config_nul': 'Конфігурація містить заборонений символ NUL.',
    'backend.invalid_backup_name': 'Некоректна назва файлу резервної копії.',
    'client_store.client_exists': 'Клієнт «{name}» уже збережений.',
    'provisioning.server_private_key_missing': 'Конфігурація сервера не містить PrivateKey.',
    'serializer.unsupported_line_type': 'Непідтримуваний тип рядка: {kind}',
    'error.with_detail': '{message}\n\nДеталі: {detail}',
})
