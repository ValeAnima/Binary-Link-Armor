# Binary Link Armor

Binary Link Armor (BLA) is a Linux desktop application for managing WireGuard tunnels through a graphical interface.

The application provides a PySide6-based GUI while privileged WireGuard operations are handled by a dedicated helper through PolicyKit.

## Features

- View WireGuard tunnels and their current state
- Connect and disconnect tunnels
- Create and edit WireGuard configurations
- Manage WireGuard peers
- Generate client configurations
- Display WireGuard client configurations as QR codes
- Export managed client configurations
- Preserve managed peer information while tunnels are offline
- Multi-language user interface
- PolicyKit-based privilege separation

## Requirements

Binary Link Armor currently targets Linux systems with:

- Python 3
- WireGuard tools
- PolicyKit
- Python virtual environment support

Python runtime dependencies:

- PySide6
- qrcode
- Pillow

## Installation

Clone or download the repository and run:

    sudo ./install.sh

The installer places the application in:

    /opt/binary-link-armor

The privileged helper is installed as:

    /usr/libexec/binary-link-armor-helper

The PolicyKit policy is installed as:

    /usr/share/polkit-1/actions/io.github.valeanima.binarylinkarmor.policy

The desktop launcher is installed as:

    /usr/share/applications/binary-link-armor.desktop

After installation, launch Binary Link Armor from the application menu or run:

    /opt/binary-link-armor/.venv/bin/python /opt/binary-link-armor/bla.py

## Development

Create a virtual environment:

    python3 -m venv .venv
    source .venv/bin/activate

Install development dependencies:

    pip install -r requirements-dev.txt

Run the application:

    python bla.py

Run tests:

    pytest -q

## Uninstallation

Run:

    sudo ./uninstall.sh

User-managed client data stored under:

    ~/.local/share/binary-link-armor

is intentionally not removed by the uninstall script.

## Security model

Binary Link Armor does not run the graphical application as root.

Operations requiring elevated privileges are delegated to:

    /usr/libexec/binary-link-armor-helper

through PolicyKit actions in the namespace:

    io.github.valeanima.binarylinkarmor

WireGuard configuration files remain under:

    /etc/wireguard

## Project status

Binary Link Armor is currently under active development.

Interfaces, storage formats and installation procedures may change before the first stable release.

## License

Binary Link Armor is released under the MIT License.

See the `LICENSE` file for details.
