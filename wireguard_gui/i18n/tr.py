STRINGS = {
    "language.name": "Türkçe",

    "app.subtitle": "Güvenli tünel kontrolü",
    "app.checking": "Kontrol ediliyor…",
    "global.no_active_tunnels": "○ Etkin tünel yok",

    "sidebar.tunnels": "TÜNELLER",
    "sidebar.add_tunnel": "+ Tünel ekle",
    "sidebar.refresh": "Yenile",

    "tunnel.active": "● ARAYÜZ ETKİN",
    "tunnel.active_description": "WireGuard arayüzü etkin.",
    "tunnel.disconnected": "○ BAĞLANTI KESİLDİ",
    "tunnel.disconnected_description": "Tünel şu anda devre dışı.",
    "tunnel.select": "Tünel seç",
    "tunnel.select_help": "Soldaki listeden bir tünel seçin.",
    "tunnel.connect": "Bağlan",
    "tunnel.disconnect": "Bağlantıyı kes",
    "tunnel.card_active": "Etkin",
    "tunnel.card_disconnected": "Bağlantı kesildi",
    "tunnel.edit": "Yapılandırmayı düzenle",
    "tunnel.delete": "Tüneli sil",

    "metric.address_title": "Adres",
    "metric.handshake_title": "Handshake",
    "metric.rx_title": "Alınan",
    "metric.tx_title": "Gönderilen",

    "metric.address": "Arayüz adresi",
    "metric.handshake": "Son peer etkinliği",
    "metric.rx": "Alınan veri",
    "metric.tx": "Gönderilen veri",

    "peer.heading": "PEERS",
    "peer.add_device": "+ Cihaz ekle",
    "peer.connect_hint": (
        "Peer bilgilerini görüntülemek için tüneli bağlayın."
    ),
}

STRINGS.update({
    "add_tunnel.title": "Tünel ekle",
    "add_tunnel.prompt": "Yeni tünelin adı:",
    "add_tunnel.ok": "Tamam",
    "add_tunnel.cancel": "İptal",

    "wizard.window_title": "Yeni tünel — {name}",
    "wizard.title": "Yeni bir tünel yapılandır",
    "wizard.description": (
        "Temel bilgileri girin. Binary Link Armor WireGuard "
        "yapılandırmasını sizin için hazırlayacaktır."
    ),

    "wizard.interface.title": "Bu cihaz",
    "wizard.interface.help": (
        "Bu, cihazın VPN içinde kullanacağı adrestir. "
        "Genellikle VPN yöneticisinden veya sunucu yapılandırmasından alınır."
    ),
    "wizard.address.title": "Bu cihazın VPN adresi",
    "wizard.address.placeholder": "örn. 10.10.0.2/24",
    "wizard.address.help": (
        "Bu VPN sunucusunun adresi değildir. Tünel içinde bu cihaza "
        "atanan özel adrestir."
    ),

    "wizard.dns_mode.title": "Hangi DNS kullanılmalı?",
    "wizard.dns_mode.system": "Sistem DNS'ini kullan",
    "wizard.dns_mode.custom": "Özel DNS kullan",
    "wizard.dns_mode.system_help": (
        "En basit seçenek. Sistem mevcut DNS ayarlarını korur."
    ),
    "wizard.dns_mode.custom_help": (
        "Tünel belirttiğiniz DNS sunucusunu kullanır."
    ),
    "wizard.dns.title": "Özel DNS sunucusu",
    "wizard.dns.placeholder": "örn. 1.1.1.1",
    "wizard.dns.help": (
        "Tünel etkin olduğunda kullanılacak DNS sunucusunun adresini girin."
    ),

    "wizard.peer.title": "Uzak taraf",
    "wizard.peer.help": (
        "Bu, bağlantı kurmak istediğiniz WireGuard sunucusu veya başka bir cihazdır."
    ),
    "wizard.public_key.title": "Sunucu / uzak cihaz genel anahtarı",
    "wizard.public_key.placeholder": "44 karakterlik WireGuard anahtarını yapıştırın",
    "wizard.public_key.help": (
        "Bağlanmak istediğiniz cihazın genel anahtarına ihtiyacınız vardır. "
        "Genellikle VPN yöneticisinden veya sunucu yapılandırmasından alınır."
    ),
    "wizard.endpoint.title": "Sunucu adresi",
    "wizard.endpoint.placeholder": "örn. vpn.example.com:51820",
    "wizard.endpoint.help": (
        "Sunucunun ana bilgisayar adını veya IP adresini ve WireGuard portunu girin."
    ),

    "wizard.routing.title": "VPN üzerinden ne geçmeli?",
    "wizard.routing.remote": "Yalnızca seçili ağ",
    "wizard.routing.full": "Tüm İnternet trafiği",
    "wizard.routing.custom": "Özel ayarlar",
    "wizard.routing.remote_help": (
        "En yaygın seçenek. İnternet normal çalışır ve yalnızca seçili ağa "
        "giden trafik VPN üzerinden geçer."
    ),
    "wizard.routing.full_help": (
        "Tüm IPv4 ve IPv6 trafiği VPN üzerinden gönderilecektir."
    ),
    "wizard.routing.custom_help": "Gelişmiş kullanıcılar için mod.",

    "wizard.allowed.title": "Uzak ağ",
    "wizard.allowed.placeholder": "örn. 10.10.0.0/24",
    "wizard.allowed.custom_placeholder": "örn. 10.10.0.0/24, 172.16.0.0/16",
    "wizard.allowed.help": (
        "Tünelin diğer tarafında erişilebilen ağı girin."
    ),
    "wizard.allowed.custom_help": (
        "Virgülle ayrılmış bir veya daha fazla ağ girin."
    ),

    "wizard.keepalive.title": "Yönlendirici/NAT arkasında bağlantıyı canlı tut",
    "wizard.keepalive.help": (
        "Dizüstü bilgisayarlar, ev ağları ve mobil cihazlar için önerilir. "
        "Binary Link Armor 25 saniyelik bir değer kullanacaktır."
    ),

    "wizard.advanced": "Gelişmiş mod",
    "wizard.cancel": "İptal",
    "wizard.create": "Tünel oluştur",

    "wizard.validation.public_key": (
        "Genel anahtar geçerli 44 karakterlik bir WireGuard anahtarı olmalıdır."
    ),
    "wizard.validation.endpoint": (
        "Port içeren bir adres girin, örn. vpn.example.com:51820."
    ),
    "wizard.validation.allowed": (
        "Geçerli bir adres veya ağ girin, örn. 10.10.0.0/24."
    ),
    "wizard.validation.keepalive": "0 ile 65535 arasında bir saniye değeri girin.",
    "wizard.validation.public_key_ok": "Genel anahtar geçerli görünüyor.",
    "wizard.validation.endpoint_ok": "Sunucu adresi geçerli görünüyor.",
    "wizard.validation.address_missing": (
        "Bu cihazın VPN adresini girin, örn. 10.10.0.2/24."
    ),
    "wizard.validation.endpoint_missing": (
        "Sunucu adresini ve portunu girin, örn. vpn.example.com:51820."
    ),
    "wizard.validation.network_missing": (
        "VPN üzerinden erişilebilen bir ağ girin, örn. 10.10.0.0/24."
    ),
    "wizard.validation.dns_missing": (
        "Bir DNS sunucusu adresi girin, örn. 1.1.1.1."
    ),

    "wizard.status.errors": "İşaretli alanları doldurun veya düzeltin.",
    "wizard.status.warnings": (
        "Yapılandırma oluşturulabilir, ancak uyarıları kontrol edin."
    ),
    "wizard.status.ready": "Yapılandırma hazır.",

    "wizard.advanced_title": "Yeni tünel — {name} — gelişmiş mod",
})

STRINGS.update({
    "device.window_title": "Cihaz ekle — {tunnel}",
    "device.title": "Cihaz ekle",
    "device.description": (
        "“{tunnel}” tüneli için yeni bir peer oluşturun. Binary Link Armor "
        "anahtarları ve QR yapılandırmasını oluşturacaktır."
    ),
    "device.name.title": "Cihaz adı",
    "device.name.placeholder": "örn. client-device",
    "device.name.help": (
        "Binary Link Armor cihazı tanımlamak için bu adı kullanır."
    ),
    "device.address.title": "Cihaz VPN adresi",
    "device.address.placeholder": "örn. 10.99.0.3/32",
    "device.address.help": (
        "Bu cihaz için WireGuard tüneli içindeki benzersiz adres."
    ),
    "device.endpoint.title": "Sunucu endpoint'i",
    "device.endpoint.placeholder": "örn. 192.168.0.150:51820",
    "device.endpoint.help": (
        "Cihazın bu WireGuard tüneline ulaşabileceği adres."
    ),
    "device.routing.title": "VPN üzerinden ne geçmeli?",
    "device.routing.remote": "Yalnızca bu tünelin ağı",
    "device.routing.full": "Tüm İnternet trafiği",
    "device.routing.custom": "Özel ayarlar",
    "device.routing.default_help": (
        "VPN ağındaki cihazlara erişmek için en güvenli seçenek."
    ),
    "device.routing.remote_help": (
        "Yalnızca belirtilen ağa giden trafik VPN üzerinden geçer."
    ),
    "device.routing.full_help": (
        "Cihazın tüm IPv4 ve IPv6 trafiği VPN üzerinden yönlendirilecektir."
    ),
    "device.routing.custom_help": (
        "Virgülle ayrılmış birden fazla ağ girebilirsiniz."
    ),
    "device.allowed.title": "VPN üzerinden erişilebilen ağlar",
    "device.allowed.placeholder": "örn. 10.99.0.0/24",
    "device.allowed.help": (
        "Virgülle ayrılmış bir veya daha fazla ağ girin."
    ),
    "device.dns.title": "DNS",
    "device.dns.system": "DNS'i değiştirme",
    "device.dns.custom": "Özel DNS",
    "device.dns_server.title": "DNS sunucusu",
    "device.dns_server.placeholder": "örn. 1.1.1.1",
    "device.dns_server.help": (
        "Bu tünel üzerinden bağlanırken kullanılan isteğe bağlı DNS."
    ),
    "device.keepalive.title": "NAT arkasında bağlantıyı canlı tut",
    "device.keepalive.help": (
        "iPhone, iPad, dizüstü bilgisayarlar ve mobil cihazlar için önerilir. Değer: 25 s."
    ),
    "device.cancel": "İptal",
    "device.create": "Cihaz oluştur",
    "device.validation.name_missing": "Bir cihaz adı girin.",
    "device.validation.address_missing": "Cihazın VPN adresini girin.",
    "device.validation.address_invalid": "Cihaz adresi geçersiz.",
    "device.validation.endpoint_missing": "Sunucu endpoint'ini girin.",
    "device.validation.endpoint_port": "Endpoint bir port içermelidir.",
    "device.validation.network_missing": "VPN üzerinden erişilebilen bir ağ girin.",
    "device.validation.dns_missing": "DNS sunucusu adresini girin.",
    "device.status.ready": "Cihaz yapılandırması hazır.",

    "global.refreshing": "Yenileniyor…",
    "global.read_error": "WireGuard okuma hatası",
    "global.active_tunnels.one": "{count} etkin tünel",
    "global.active_tunnels.other": "{count} etkin tünel",

    "peer.active_empty": "Tünel etkin, ancak hiçbir peer döndürmedi.",
    "peer.count.one": "{count} peer",
    "peer.count.other": "{count} peer",
    "peer.no_tunnel_selected": "Hiçbir tünel seçilmedi.",
})

STRINGS.update({
    "config_editor.window_title": "Yapılandırmayı düzenle — {tunnel}",
    "config_editor.title": "Yapılandırma: {tunnel}",
    "config_editor.description": (
        "WireGuard yapılandırma dosyasını doğrudan düzenliyorsunuz. "
        "Özel anahtarlar bu pencerede görünür."
    ),
    "config_editor.checking": "Yapılandırma kontrol ediliyor…",
    "config_editor.validate": "Doğrula",
    "config_editor.cancel": "İptal",
    "config_editor.save": "Kaydet",

    "config_editor.unsaved": "Kaydedilmemiş değişiklikler",
    "config_editor.changed": (
        "Yapılandırma değiştirildi — doğrulamayı çalıştırın."
    ),
    "config_editor.more": " (+{count} daha)",

    "config_editor.valid_warning": (
        "Yapılandırma geçerli. Uyarı: {message}{suffix}"
    ),
    "config_editor.valid": "Yapılandırma geçerli.",

    "config_editor.invalid_title": "Geçersiz yapılandırma",
    "config_editor.invalid_body": (
        "Yapılandırma hatalar içeriyor. "
        "Kaydetmeden önce düzeltin."
    ),

    "config_editor.discard_title": "Kaydedilmemiş değişiklikler",
    "config_editor.discard_body": (
        "Yapılandırma kaydedilmemiş değişiklikler içeriyor.\n\n"
        "Bunları silmek istediğinizden emin misiniz?"
    ),
    "config_editor.discard": "Sil",
    "config_editor.keep_editing": "İptal",
})

STRINGS.update({
    "qr.window_title": "WireGuard yapılandırması",
    "qr.heading": "Kodu WireGuard uygulamasında tarayın",
    "qr.help": (
        "iPad veya iPhone'da WireGuard'ı açın, "
        "“Add a Tunnel” → “Create from QR Code” seçeneğini seçin "
        "ve kodu tarayın."
    ),
    "qr.warning": (
        "Bu kod yapılandırmanın özel anahtarını içerir. "
        "Bunu bir parola gibi koruyun."
    ),
    "qr.done": "Bitti",
})

STRINGS.update({
    "peer_card.show_qr": "QR göster",
    "peer_card.export": 'Yapılandırmayı dışa aktar',
    "peer_card.edit_peer": 'Edit peer',
    "peer_card.copy_public_key": 'Copy PublicKey',
    "peer_card.edit_peer_description": 'Edit the WireGuard parameters for this peer.',
    "peer_card.peer_not_found": "Peer was not found in the tunnel configuration.",
    "peer_card.revoke": 'Erişimi iptal et',
    "peer_card.revoke_confirm": '“{name}” cihazının erişimi iptal edilsin mi?',
    "peer_card.rename": 'Yeniden adlandır',
    "peer_card.rename_prompt": 'Yeni cihaz adı:',
    "peer_card.endpoint": "UÇ NOKTA",
    "peer_card.allowed_ips": "İZİN VERİLEN IP'LER",
    "peer_card.public_key": "AÇIK ANAHTAR",
    "peer_card.handshake": "HANDSHAKE",

    "peer_card.no_handshake": "Handshake yok",
    "peer_card.connected": "BAĞLI",
    "peer_card.inactive": "ETKİN DEĞİL",
    "peer_card.revoked": 'ERİŞİM İPTAL EDİLDİ',
    "peer_card.status_no_handshake": "HANDSHAKE YOK",
    "peer_card.tunnel_disconnected": 'TÜNEL BAĞLANTISI KESİK',

    "peer_card.seconds_ago": "{count} sn önce",
    "peer_card.minutes_ago": "{count} dk önce",
    "peer_card.hours_ago": "{count} sa önce",
    "peer_card.days_ago": "{count} gün önce",

    "peer_card.rx": "RX",
    "peer_card.tx": "TX",
})

STRINGS.update({
    "editor.no_changes_title": "Değişiklik yok",
    "editor.no_changes_body": "Yapılandırma değiştirilmedi.",

    "editor.active_title": "Etkin tünel",
    "editor.active_text": "“{tunnel}” tüneli etkin.",
    "editor.active_info": (
        "Yapılandırma değişikliklerinin uygulanması için "
        "tünelin yeniden başlatılması gerekir."
    ),
    "editor.save_only": "Yeniden başlatmadan kaydet",
    "editor.save_restart": "Kaydet ve yeniden başlat",
    "editor.cancel": "İptal",

    "editor.restart_success_title": "Tünel yeniden başlatıldı",
    "editor.restart_success_body": (
        "Yapılandırma kaydedildi ve tünel yeniden başlatıldı."
    ),
    "editor.previous_backup": (
        "\n\nÖnceki yapılandırmanın yedeği:\n{path}"
    ),

    "editor.restart_failed_title": "Tünel yeniden başlatılamadı",
    "editor.restart_failed_body": (
        "Yapılandırma kaydedildi ancak tünel yeniden başlatılamadı."
    ),
    "editor.restore_previous": "Önceki yapılandırmayı geri yükle",
    "editor.close": "Kapat",

    "editor.restore_failed_title": "Yapılandırma geri yüklenemedi",

    "editor.restored_title": "Yapılandırma geri yüklendi",
    "editor.restored_body": "Önceki yapılandırma geri yüklendi.",
    "editor.recovery_backup": (
        "\n\nAz önce geri alınan yapılandırmanın da yedeği oluşturuldu:\n{path}"
    ),
    "editor.retry_restart": (
        "\n\nTüneli yeniden başlatmayı tekrar denemek ister misiniz?"
    ),

    "editor.still_down_title": "Tünel hâlâ kullanılamıyor",
    "editor.still_down_body": (
        "Önceki yapılandırma geri yüklendi ancak tünel hâlâ "
        "yeniden başlatılamadı.\n\n{error}"
    ),
    "editor.restored_restarted_body": (
        "Önceki yapılandırma geri yüklendi ve tünel yeniden başlatıldı."
    ),

    "editor.saved_title": "Yapılandırma kaydedildi",
    "editor.saved_body": "Yapılandırma kaydedildi.",
    "editor.backup_created": "\n\nYedek oluşturuldu:\n{path}",
    "editor.restart_pending": (
        "\n\nTünel hâlâ önceki yapılandırmayı kullanıyor. "
        "Değişiklikler yeniden başlatıldıktan sonra uygulanacak."
    ),
})

STRINGS.update({
    "tunnel.disconnected_status": "○ BAĞLANTI KESİLDİ",
    "metric.handshake_title": "Handshake",
    "metric.handshake_description": "Son peer etkinliği",
    "peer.section_title": "PEERS",
    "peer.connect_button": "Bağlan",
    "peer.zero": "0 peer",

    "context.undo": "Geri al",
    "context.redo": "Yinele",
    "context.cut": "Kes",
    "context.copy": "Kopyala",
    "context.paste": "Yapıştır",
    "context.delete": "Sil",
    "context.select_all": "Tümünü seç",
})

STRINGS.update({
    "actions.name_empty": "Tünel adı boş olamaz.",
    "actions.name_invalid": (
        "Geçersiz tünel adı.\n\n"
        "Yalnızca harfler, rakamlar ve şu karakterlere izin verilir: _ . -\n"
        "Maksimum uzunluk: 15 karakter."
    ),
    "actions.name_exists": "“{name}” tüneli zaten mevcut.",

    "actions.created_title": "Tünel oluşturuldu",
    "actions.created_body": "“{name}” tüneli oluşturuldu.",

    "actions.device_add_failed_title": "Cihaz eklenemedi",

    "actions.delete_title": "Tüneli sil",
    "actions.delete_active_body": (
        "Etkin bir tünel silinemez.\n\n"
        "Önce bağlantısını kesin."
    ),
    "actions.delete_confirm_body": (
        "“{tunnel}” tünelini silmek istediğinizden emin misiniz?\n\n"
        "Yapılandırma dosyası /etc/wireguard dizininden kaldırılacak."
    ),

    "actions.deleted_title": "Tünel silindi",
    "actions.deleted_body": "“{tunnel}” tüneli silindi.",
})

STRINGS.update({
    'validation.tunnel_name': 'Tünel adı yalnızca harf, rakam, nokta, alt çizgi ve kısa çizgi içerebilir ve 1 ile 15 karakter uzunluğunda olmalıdır.',
    'validation.interface_private_key_missing': 'Arayüzün özel anahtarı eksik.',
    'validation.interface_private_key_invalid': 'Özel anahtar geçerli bir 32 bayt WireGuard Base64 anahtarı değil.',
    'validation.interface_address_missing': 'Arayüz için yapılandırılmış bir IP adresi yok.',
    'validation.interface_address_invalid': 'Geçersiz arayüz adresi: {address}',
    'validation.interface_dns_invalid': 'Geçersiz DNS sunucusu: {dns}',
    'validation.interface_listen_port': 'ListenPort 1 ile 65535 arasında bir sayı olmalıdır.',
    'validation.interface_mtu': 'MTU 576 ile 65535 arasında bir sayı olmalıdır.',
    'validation.peer_public_key_missing': 'Peer {peer}: genel anahtar eksik.',
    'validation.peer_public_key_invalid': 'Peer {peer}: genel anahtarın biçimi geçersiz.',
    'validation.peer_preshared_key_invalid': 'Peer {peer}: PresharedKey biçimi geçersiz.',
    'validation.peer_allowed_missing': 'Peer {peer}: AllowedIPs eksik.',
    'validation.peer_allowed_invalid': 'Peer {peer}: geçersiz AllowedIPs: {value}',
    'validation.peer_endpoint_invalid': 'Peer {peer}: endpoint host:port veya [IPv6]:port biçiminde olmalıdır.',
    'validation.peer_keepalive_invalid': 'Peer {peer}: PersistentKeepalive 0 ile 65535 arasında bir sayı olmalıdır.',
    'parser.interface_duplicate': 'Yapılandırma yalnızca bir [Interface] bölümü içerebilir.',
    'parser.interface_before_peer': '[Interface] bölümü [Peer] bölümlerinden önce gelmelidir.',
    'parser.peer_before_interface': 'Bir [Peer] bölümü [Interface] bölümünden önce gelemez.',
    'parser.unknown_section': 'Bilinmeyen bölüm [{section}].',
    'parser.option_outside_section': 'Seçenek bir bölümün dışında.',
    'parser.interface_missing': 'Gerekli [Interface] bölümü eksik.',
    'parser.section_header_invalid': 'Geçersiz bölüm başlığı.',
    'parser.section_name_empty': 'Bölüm adı boş.',
    'parser.option_expected': 'Anahtar = Değer biçiminde bir seçenek bekleniyordu.',
    'parser.option_name_empty': 'Seçenek adı boş.',
    'parser.line_error': 'Satır {line}: {message}',
})

STRINGS.update({
    'backend.invalid_tunnel_name': 'Geçersiz tünel adı.',
    'backend.timeout': 'Yetkilendirme veya işlem zaman aşımına uğradı.',
    'backend.pkexec_missing': 'pkexec programı bulunamadı.',
    'backend.authorization_cancelled': 'Yetkilendirme iptal edildi.',
    'backend.authorization_failed': 'Yetkilendirme başarısız oldu.',
    'backend.helper_no_response': 'Yardımcı program bir yanıt döndürmedi.',
    'backend.helper_invalid_json': 'Yardımcı program geçersiz bir yanıt döndürdü.',
    'backend.helper_invalid_format': 'Yardımcı program geçersiz biçimde bir yanıt döndürdü.',
    'backend.operation_failed': 'İşlem başarısız oldu.',
    'backend.invalid_tunnel_list': 'Yardımcı program geçersiz bir tünel listesi döndürdü.',
    'backend.invalid_snapshot': 'Yardımcı program geçersiz bir snapshot döndürdü.',
    'backend.config_missing': 'Yardımcı program yapılandırma içeriğini döndürmedi.',
    'backend.private_key_generate_failed': 'WireGuard özel anahtarı oluşturulamadı.',
    'backend.genkey_failed': 'wg genkey komutu başarısız oldu.',
    'backend.genkey_empty': 'wg genkey boş bir anahtar döndürdü.',
    'backend.private_key_empty': 'Özel anahtar boş olamaz.',
    'backend.public_key_generate_failed': 'Genel anahtar türetilemedi.',
    'backend.pubkey_failed': 'wg pubkey komutu başarısız oldu.',
    'backend.pubkey_empty': 'wg pubkey boş bir anahtar döndürdü.',
    'backend.config_empty': 'Yapılandırma boş olamaz.',
    'backend.config_nul': 'Yapılandırma yasak bir NUL karakteri içeriyor.',
    'backend.invalid_backup_name': 'Geçersiz yedek dosya adı.',
    'client_store.client_exists': '“{name}” istemcisi zaten kayıtlı.',
    'provisioning.server_private_key_missing': 'Sunucu yapılandırması PrivateKey içermiyor.',
    'serializer.unsupported_line_type': 'Desteklenmeyen satır türü: {kind}',
    'error.with_detail': '{message}\n\nAyrıntılar: {detail}',
})
