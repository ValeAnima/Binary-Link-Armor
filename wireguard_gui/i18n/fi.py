STRINGS = {
    "language.name": "Suomi",

    "app.subtitle": "Turvallinen tunnelinhallinta",
    "app.checking": "Tarkistetaan…",
    "global.no_active_tunnels": "○ Ei aktiivisia tunneleita",

    "sidebar.tunnels": "TUNNELIT",
    "sidebar.add_tunnel": "+ Lisää tunneli",
    "sidebar.refresh": "Päivitä",

    "tunnel.active": "● LIITTYMÄ AKTIIVINEN",
    "tunnel.active_description": "WireGuard-liittymä on aktiivinen.",
    "tunnel.disconnected": "○ KATKAISTU",
    "tunnel.disconnected_description": "Tunneli on tällä hetkellä pois käytöstä.",
    "tunnel.select": "Valitse tunneli",
    "tunnel.select_help": "Valitse tunneli vasemmalla olevasta luettelosta.",
    "tunnel.connect": "Yhdistä",
    "tunnel.disconnect": "Katkaise",
    "tunnel.card_active": "Aktiivinen",
    "tunnel.card_disconnected": "Katkaistu",
    "tunnel.edit": "Muokkaa määrityksiä",
    "tunnel.delete": "Poista tunneli",

    "metric.address_title": "Osoite",
    "metric.handshake_title": "Handshake",
    "metric.rx_title": "Vastaanotettu",
    "metric.tx_title": "Lähetetty",

    "metric.address": "Liittymän osoite",
    "metric.handshake": "Viimeisin peer-aktiivisuus",
    "metric.rx": "Vastaanotetut tiedot",
    "metric.tx": "Lähetetyt tiedot",

    "peer.heading": "PEERS",
    "peer.add_device": "+ Lisää laite",
    "peer.connect_hint": (
        "Yhdistä tunneli nähdäksesi peer-tiedot."
    ),
}

STRINGS.update({
    "add_tunnel.title": "Lisää tunneli",
    "add_tunnel.prompt": "Uuden tunnelin nimi:",
    "add_tunnel.ok": "OK",
    "add_tunnel.cancel": "Peruuta",

    "wizard.window_title": "Uusi tunneli — {name}",
    "wizard.title": "Määritä uusi tunneli",
    "wizard.description": (
        "Anna perustiedot. Binary Link Armor valmistelee "
        "WireGuard-määrityksen puolestasi."
    ),

    "wizard.interface.title": "Tämä laite",
    "wizard.interface.help": (
        "Tämä on osoite, jota laite käyttää VPN:n sisällä. "
        "Saat sen yleensä VPN-ylläpitäjältä tai palvelimen määrityksistä."
    ),
    "wizard.address.title": "Tämän laitteen VPN-osoite",
    "wizard.address.placeholder": "esim. 10.10.0.2/24",
    "wizard.address.help": (
        "Tämä ei ole VPN-palvelimen osoite. Se on tälle laitteelle "
        "tunnelin sisällä määritetty yksityinen osoite."
    ),

    "wizard.dns_mode.title": "Mitä DNS:ää käytetään?",
    "wizard.dns_mode.system": "Käytä järjestelmän DNS:ää",
    "wizard.dns_mode.custom": "Käytä omaa DNS:ää",
    "wizard.dns_mode.system_help": (
        "Yksinkertaisin vaihtoehto. Järjestelmä säilyttää nykyiset DNS-asetukset."
    ),
    "wizard.dns_mode.custom_help": (
        "Tunneli käyttää määrittämääsi DNS-palvelinta."
    ),
    "wizard.dns.title": "Oma DNS-palvelin",
    "wizard.dns.placeholder": "esim. 1.1.1.1",
    "wizard.dns.help": (
        "Anna DNS-palvelimen osoite, jota käytetään tunnelin ollessa aktiivinen."
    ),

    "wizard.peer.title": "Etäpää",
    "wizard.peer.help": (
        "Tämä on WireGuard-palvelin tai muu laite, johon haluat muodostaa yhteyden."
    ),
    "wizard.public_key.title": "Palvelimen / etälaitteen julkinen avain",
    "wizard.public_key.placeholder": "liitä 44-merkkinen WireGuard-avain",
    "wizard.public_key.help": (
        "Tarvitset sen laitteen julkisen avaimen, johon haluat muodostaa yhteyden. "
        "Saat sen yleensä VPN-ylläpitäjältä tai palvelimen määrityksistä."
    ),
    "wizard.endpoint.title": "Palvelimen osoite",
    "wizard.endpoint.placeholder": "esim. vpn.example.com:51820",
    "wizard.endpoint.help": (
        "Anna palvelimen isäntänimi tai IP-osoite ja WireGuard-portti."
    ),

    "wizard.routing.title": "Mitä VPN:n kautta kulkee?",
    "wizard.routing.remote": "Vain valittu verkko",
    "wizard.routing.full": "Kaikki Internet-liikenne",
    "wizard.routing.custom": "Mukautetut asetukset",
    "wizard.routing.remote_help": (
        "Yleisin vaihtoehto. Internet toimii normaalisti, ja vain valittuun "
        "verkkoon menevä liikenne kulkee VPN:n kautta."
    ),
    "wizard.routing.full_help": (
        "Kaikki IPv4- ja IPv6-liikenne ohjataan VPN:n kautta."
    ),
    "wizard.routing.custom_help": "Tila edistyneille käyttäjille.",

    "wizard.allowed.title": "Etäverkko",
    "wizard.allowed.placeholder": "esim. 10.10.0.0/24",
    "wizard.allowed.custom_placeholder": "esim. 10.10.0.0/24, 172.16.0.0/16",
    "wizard.allowed.help": (
        "Anna tunnelin toisessa päässä käytettävissä oleva verkko."
    ),
    "wizard.allowed.custom_help": (
        "Anna yksi tai useampi verkko pilkuilla erotettuna."
    ),

    "wizard.keepalive.title": "Pidä yhteys aktiivisena reitittimen/NAT:n takana",
    "wizard.keepalive.help": (
        "Suositellaan kannettaville tietokoneille, kotiverkoille ja mobiililaitteille. "
        "Binary Link Armor käyttää arvoa 25 sekuntia."
    ),

    "wizard.advanced": "Edistynyt tila",
    "wizard.cancel": "Peruuta",
    "wizard.create": "Luo tunneli",

    "wizard.validation.public_key": (
        "Julkisen avaimen on oltava kelvollinen 44-merkkinen WireGuard-avain."
    ),
    "wizard.validation.endpoint": (
        "Anna osoite ja portti, esim. vpn.example.com:51820."
    ),
    "wizard.validation.allowed": (
        "Anna kelvollinen osoite tai verkko, esim. 10.10.0.0/24."
    ),
    "wizard.validation.keepalive": "Anna sekuntimäärä väliltä 0–65535.",
    "wizard.validation.public_key_ok": "Julkinen avain näyttää kelvolliselta.",
    "wizard.validation.endpoint_ok": "Palvelimen osoite näyttää kelvolliselta.",
    "wizard.validation.address_missing": (
        "Anna tämän laitteen VPN-osoite, esim. 10.10.0.2/24."
    ),
    "wizard.validation.endpoint_missing": (
        "Anna palvelimen osoite ja portti, esim. vpn.example.com:51820."
    ),
    "wizard.validation.network_missing": (
        "Anna VPN:n kautta käytettävissä oleva verkko, esim. 10.10.0.0/24."
    ),
    "wizard.validation.dns_missing": (
        "Anna DNS-palvelimen osoite, esim. 1.1.1.1."
    ),

    "wizard.status.errors": "Täytä tai korjaa korostetut kentät.",
    "wizard.status.warnings": (
        "Määritys voidaan luoda, mutta tarkista varoitukset."
    ),
    "wizard.status.ready": "Määritys on valmis.",

    "wizard.advanced_title": "Uusi tunneli — {name} — edistynyt tila",
})

STRINGS.update({
    "device.window_title": "Lisää laite — {tunnel}",
    "device.title": "Lisää laite",
    "device.description": (
        "Luo uusi peer tunnelille “{tunnel}”. Binary Link Armor "
        "luo avaimet ja QR-määrityksen."
    ),
    "device.name.title": "Laitteen nimi",
    "device.name.placeholder": "esim. client-device",
    "device.name.help": (
        "Binary Link Armor käyttää tätä nimeä laitteen tunnistamiseen."
    ),
    "device.address.title": "Laitteen VPN-osoite",
    "device.address.placeholder": "esim. 10.99.0.3/32",
    "device.address.help": (
        "Tämän laitteen yksilöllinen osoite WireGuard-tunnelissa."
    ),
    "device.endpoint.title": "Palvelimen endpoint",
    "device.endpoint.placeholder": "esim. 192.168.0.150:51820",
    "device.endpoint.help": (
        "Osoite, josta laite tavoittaa tämän WireGuard-tunnelin."
    ),
    "device.routing.title": "Mitä VPN:n kautta kulkee?",
    "device.routing.remote": "Vain tämän tunnelin verkko",
    "device.routing.full": "Kaikki Internet-liikenne",
    "device.routing.custom": "Mukautetut asetukset",
    "device.routing.default_help": (
        "Turvallisin vaihtoehto VPN-verkon laitteiden käyttämiseen."
    ),
    "device.routing.remote_help": (
        "Vain määritettyyn verkkoon menevä liikenne kulkee VPN:n kautta."
    ),
    "device.routing.full_help": (
        "Laitteen kaikki IPv4- ja IPv6-liikenne reititetään VPN:n kautta."
    ),
    "device.routing.custom_help": (
        "Voit antaa useita verkkoja pilkuilla erotettuna."
    ),
    "device.allowed.title": "VPN:n kautta käytettävissä olevat verkot",
    "device.allowed.placeholder": "esim. 10.99.0.0/24",
    "device.allowed.help": (
        "Anna yksi tai useampi verkko pilkuilla erotettuna."
    ),
    "device.dns.title": "DNS",
    "device.dns.system": "Älä muuta DNS:ää",
    "device.dns.custom": "Oma DNS",
    "device.dns_server.title": "DNS-palvelin",
    "device.dns_server.placeholder": "esim. 1.1.1.1",
    "device.dns_server.help": (
        "Valinnainen DNS, jota käytetään tämän tunnelin kautta yhdistettäessä."
    ),
    "device.keepalive.title": "Pidä yhteys aktiivisena NAT:n takana",
    "device.keepalive.help": (
        "Suositellaan iPhonelle, iPadille, kannettaville ja mobiililaitteille. Arvo: 25 s."
    ),
    "device.cancel": "Peruuta",
    "device.create": "Luo laite",
    "device.validation.name_missing": "Anna laitteen nimi.",
    "device.validation.address_missing": "Anna laitteen VPN-osoite.",
    "device.validation.address_invalid": "Laitteen osoite ei kelpaa.",
    "device.validation.endpoint_missing": "Anna palvelimen endpoint.",
    "device.validation.endpoint_port": "Endpointin on sisällettävä portti.",
    "device.validation.network_missing": "Anna VPN:n kautta käytettävissä oleva verkko.",
    "device.validation.dns_missing": "Anna DNS-palvelimen osoite.",
    "device.status.ready": "Laitteen määritys on valmis.",

    "global.refreshing": "Päivitetään…",
    "global.read_error": "WireGuardin lukeminen epäonnistui",
    "global.active_tunnels.one": "{count} aktiivinen tunneli",
    "global.active_tunnels.other": "{count} aktiivista tunnelia",

    "peer.active_empty": "Tunneli on aktiivinen, mutta se ei palauttanut yhtään peeriä.",
    "peer.count.one": "{count} peer",
    "peer.count.other": "{count} peeriä",
    "peer.no_tunnel_selected": "Tunnelia ei ole valittu.",
})

STRINGS.update({
    "config_editor.window_title": "Muokkaa määritystä — {tunnel}",
    "config_editor.title": "Määritys: {tunnel}",
    "config_editor.description": (
        "Muokkaat WireGuard-määritystiedostoa suoraan. "
        "Yksityiset avaimet näkyvät tässä ikkunassa."
    ),
    "config_editor.checking": "Tarkistetaan määritystä…",
    "config_editor.validate": "Tarkista",
    "config_editor.cancel": "Peruuta",
    "config_editor.save": "Tallenna",

    "config_editor.unsaved": "Tallentamattomat muutokset",
    "config_editor.changed": (
        "Määritystä on muutettu — suorita tarkistus."
    ),
    "config_editor.more": " (+{count} lisää)",

    "config_editor.valid_warning": (
        "Määritys on kelvollinen. Varoitus: {message}{suffix}"
    ),
    "config_editor.valid": "Määritys on kelvollinen.",

    "config_editor.invalid_title": "Virheellinen määritys",
    "config_editor.invalid_body": (
        "Määritys sisältää virheitä. "
        "Korjaa ne ennen tallentamista."
    ),

    "config_editor.discard_title": "Tallentamattomat muutokset",
    "config_editor.discard_body": (
        "Määritys sisältää tallentamattomia muutoksia.\n\n"
        "Haluatko varmasti hylätä ne?"
    ),
    "config_editor.discard": "Hylkää",
    "config_editor.keep_editing": "Peruuta",
})

STRINGS.update({
    "qr.window_title": "WireGuard-määritys",
    "qr.heading": "Skannaa koodi WireGuard-sovelluksessa",
    "qr.help": (
        "Avaa WireGuard iPadilla tai iPhonella, valitse "
        "“Add a Tunnel” → “Create from QR Code” ja skannaa koodi."
    ),
    "qr.warning": (
        "Tämä koodi sisältää määrityksen yksityisen avaimen. "
        "Käsittele sitä kuin salasanaa."
    ),
    "qr.done": "Valmis",
})

STRINGS.update({
    "peer_card.show_qr": "Näytä QR",
    "peer_card.export": 'Vie määritys',
    "peer_card.edit_peer": 'Edit peer',
    "peer_card.copy_public_key": 'Copy PublicKey',
    "peer_card.edit_peer_description": 'Edit the WireGuard parameters for this peer.',
    "peer_card.peer_not_found": "Peer was not found in the tunnel configuration.",
    "peer_card.revoke": 'Peru käyttöoikeus',
    "peer_card.revoke_confirm": 'Perutaanko laitteen “{name}” käyttöoikeus?',
    "peer_card.rename": 'Nimeä uudelleen',
    "peer_card.rename_prompt": 'Uusi laitteen nimi:',
    "peer_card.endpoint": "PÄÄTEPISTE",
    "peer_card.allowed_ips": "SALLITUT IP-OSOITTEET",
    "peer_card.public_key": "JULKINEN AVAIN",
    "peer_card.handshake": "HANDSHAKE",

    "peer_card.no_handshake": "Ei handshakea",
    "peer_card.connected": "YHDISTETTY",
    "peer_card.inactive": "EI AKTIIVINEN",
    "peer_card.revoked": 'KÄYTTÖOIKEUS PERUTTU',
    "peer_card.status_no_handshake": "EI HANDSHAKEA",
    "peer_card.tunnel_disconnected": 'TUNNELI KATKAISTU',

    "peer_card.seconds_ago": "{count} s sitten",
    "peer_card.minutes_ago": "{count} min sitten",
    "peer_card.hours_ago": "{count} h sitten",
    "peer_card.days_ago": "{count} pv sitten",

    "peer_card.rx": "RX",
    "peer_card.tx": "TX",
})

STRINGS.update({
    "editor.no_changes_title": "Ei muutoksia",
    "editor.no_changes_body": "Määritystä ei ole muutettu.",

    "editor.active_title": "Aktiivinen tunneli",
    "editor.active_text": "Tunneli “{tunnel}” on aktiivinen.",
    "editor.active_info": (
        "Tunneli on käynnistettävä uudelleen, jotta määritysmuutokset "
        "tulevat voimaan."
    ),
    "editor.save_only": "Tallenna ilman uudelleenkäynnistystä",
    "editor.save_restart": "Tallenna ja käynnistä uudelleen",
    "editor.cancel": "Peruuta",

    "editor.restart_success_title": "Tunneli käynnistetty uudelleen",
    "editor.restart_success_body": (
        "Määritys on tallennettu ja tunneli käynnistetty uudelleen."
    ),
    "editor.previous_backup": (
        "\n\nEdellisen määrityksen varmuuskopio:\n{path}"
    ),

    "editor.restart_failed_title": "Tunnelin uudelleenkäynnistys epäonnistui",
    "editor.restart_failed_body": (
        "Määritys tallennettiin, mutta tunnelia ei voitu käynnistää uudelleen."
    ),
    "editor.restore_previous": "Palauta edellinen määritys",
    "editor.close": "Sulje",

    "editor.restore_failed_title": "Määritystä ei voitu palauttaa",

    "editor.restored_title": "Määritys palautettu",
    "editor.restored_body": "Edellinen määritys on palautettu.",
    "editor.recovery_backup": (
        "\n\nJuuri palautetusta määrityksestä luotiin myös "
        "varmuuskopio:\n{path}"
    ),
    "editor.retry_restart": (
        "\n\nHaluatko yrittää käynnistää tunnelin uudelleen?"
    ),

    "editor.still_down_title": "Tunneli ei ole vieläkään käytettävissä",
    "editor.still_down_body": (
        "Edellinen määritys palautettiin, mutta tunnelin "
        "uudelleenkäynnistys epäonnistui edelleen.\n\n{error}"
    ),
    "editor.restored_restarted_body": (
        "Edellinen määritys palautettiin ja tunneli käynnistettiin uudelleen."
    ),

    "editor.saved_title": "Määritys tallennettu",
    "editor.saved_body": "Määritys on tallennettu.",
    "editor.backup_created": "\n\nVarmuuskopio luotu:\n{path}",
    "editor.restart_pending": (
        "\n\nTunneli käyttää edelleen edellistä määritystä. "
        "Muutokset tulevat voimaan uudelleenkäynnistyksen jälkeen."
    ),
})

STRINGS.update({
    "tunnel.disconnected_status": "○ EI YHDISTETTY",
    "metric.handshake_title": "Handshake",
    "metric.handshake_description": "Viimeisin peer-aktiivisuus",
    "peer.section_title": "PEERS",
    "peer.connect_button": "Yhdistä",
    "peer.zero": "0 peeriä",

    "context.undo": "Kumoa",
    "context.redo": "Tee uudelleen",
    "context.cut": "Leikkaa",
    "context.copy": "Kopioi",
    "context.paste": "Liitä",
    "context.delete": "Poista",
    "context.select_all": "Valitse kaikki",
})

STRINGS.update({
    "actions.name_empty": "Tunnelin nimi ei voi olla tyhjä.",
    "actions.name_invalid": (
        "Virheellinen tunnelin nimi.\n\n"
        "Vain kirjaimet, numerot ja seuraavat merkit ovat sallittuja: _ . -\n"
        "Enimmäispituus: 15 merkkiä."
    ),
    "actions.name_exists": "Tunneli “{name}” on jo olemassa.",

    "actions.created_title": "Tunneli luotu",
    "actions.created_body": "Tunneli “{name}” on luotu.",

    "actions.device_add_failed_title": "Laitetta ei voitu lisätä",

    "actions.delete_title": "Poista tunneli",
    "actions.delete_active_body": (
        "Aktiivista tunnelia ei voi poistaa.\n\n"
        "Katkaise yhteys ensin."
    ),
    "actions.delete_confirm_body": (
        "Haluatko varmasti poistaa tunnelin “{tunnel}”?\n\n"
        "Määritystiedosto poistetaan hakemistosta /etc/wireguard."
    ),

    "actions.deleted_title": "Tunneli poistettu",
    "actions.deleted_body": "Tunneli “{tunnel}” on poistettu.",
})

STRINGS.update({
    'validation.tunnel_name': 'Tunnelin nimi voi sisältää vain kirjaimia, numeroita, pisteitä, alaviivoja ja yhdysmerkkejä, ja sen pituuden on oltava 1–15 merkkiä.',
    'validation.interface_private_key_missing': 'Liitännän yksityinen avain puuttuu.',
    'validation.interface_private_key_invalid': 'Yksityinen avain ei ole kelvollinen 32 tavun WireGuard Base64 -avain.',
    'validation.interface_address_missing': 'Liitännälle ei ole määritetty IP-osoitetta.',
    'validation.interface_address_invalid': 'Virheellinen liitännän osoite: {address}',
    'validation.interface_dns_invalid': 'Virheellinen DNS-palvelin: {dns}',
    'validation.interface_listen_port': 'ListenPort-arvon on oltava numero väliltä 1–65535.',
    'validation.interface_mtu': 'MTU-arvon on oltava numero väliltä 576–65535.',
    'validation.peer_public_key_missing': 'Peer {peer}: julkinen avain puuttuu.',
    'validation.peer_public_key_invalid': 'Peer {peer}: julkisen avaimen muoto on virheellinen.',
    'validation.peer_preshared_key_invalid': 'Peer {peer}: PresharedKey-avaimen muoto on virheellinen.',
    'validation.peer_allowed_missing': 'Peer {peer}: AllowedIPs puuttuu.',
    'validation.peer_allowed_invalid': 'Peer {peer}: virheellinen AllowedIPs: {value}',
    'validation.peer_endpoint_invalid': 'Peer {peer}: endpointin on oltava muodossa host:port tai [IPv6]:port.',
    'validation.peer_keepalive_invalid': 'Peer {peer}: PersistentKeepalive-arvon on oltava numero väliltä 0–65535.',
    'parser.interface_duplicate': 'Määritys voi sisältää vain yhden [Interface]-osion.',
    'parser.interface_before_peer': '[Interface]-osion on oltava ennen [Peer]-osioita.',
    'parser.peer_before_interface': '[Peer]-osio ei voi olla ennen [Interface]-osiota.',
    'parser.unknown_section': 'Tuntematon osio [{section}].',
    'parser.option_outside_section': 'Asetus on osion ulkopuolella.',
    'parser.interface_missing': 'Pakollinen [Interface]-osio puuttuu.',
    'parser.section_header_invalid': 'Virheellinen osion otsikko.',
    'parser.section_name_empty': 'Osion nimi on tyhjä.',
    'parser.option_expected': 'Odotettiin asetusta muodossa Avain = Arvo.',
    'parser.option_name_empty': 'Asetuksen nimi on tyhjä.',
    'parser.line_error': 'Rivi {line}: {message}',
})

STRINGS.update({
    'backend.invalid_tunnel_name': 'Virheellinen tunnelin nimi.',
    'backend.timeout': 'Valtuutus tai toiminto aikakatkaistiin.',
    'backend.pkexec_missing': 'Ohjelmaa pkexec ei löytynyt.',
    'backend.authorization_cancelled': 'Valtuutus peruutettiin.',
    'backend.authorization_failed': 'Valtuutus epäonnistui.',
    'backend.helper_no_response': 'Apuohjelma ei palauttanut vastausta.',
    'backend.helper_invalid_json': 'Apuohjelma palautti virheellisen vastauksen.',
    'backend.helper_invalid_format': 'Apuohjelma palautti vastauksen virheellisessä muodossa.',
    'backend.operation_failed': 'Toiminto epäonnistui.',
    'backend.invalid_tunnel_list': 'Apuohjelma palautti virheellisen tunneliluettelon.',
    'backend.invalid_snapshot': 'Apuohjelma palautti virheellisen tilannekuvan.',
    'backend.config_missing': 'Apuohjelma ei palauttanut määrityksen sisältöä.',
    'backend.private_key_generate_failed': 'WireGuardin yksityisen avaimen luominen epäonnistui.',
    'backend.genkey_failed': 'Komento wg genkey epäonnistui.',
    'backend.genkey_empty': 'wg genkey palautti tyhjän avaimen.',
    'backend.private_key_empty': 'Yksityinen avain ei voi olla tyhjä.',
    'backend.public_key_generate_failed': 'Julkisen avaimen johtaminen epäonnistui.',
    'backend.pubkey_failed': 'Komento wg pubkey epäonnistui.',
    'backend.pubkey_empty': 'wg pubkey palautti tyhjän avaimen.',
    'backend.config_empty': 'Määritys ei voi olla tyhjä.',
    'backend.config_nul': 'Määritys sisältää kielletyn NUL-merkin.',
    'backend.invalid_backup_name': 'Virheellinen varmuuskopiotiedoston nimi.',
    'client_store.client_exists': 'Asiakas “{name}” on jo tallennettu.',
    'provisioning.server_private_key_missing': 'Palvelimen määritys ei sisällä PrivateKey-arvoa.',
    'serializer.unsupported_line_type': 'Tukematon rivityyppi: {kind}',
    'error.with_detail': '{message}\n\nTiedot: {detail}',
})
