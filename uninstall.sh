#!/usr/bin/env bash
set -euo pipefail

APP_DIR="/opt/binary-link-armor"
HELPER="/usr/libexec/binary-link-armor-helper"
POLICY="/usr/share/polkit-1/actions/io.github.valeanima.binarylinkarmor.policy"
DESKTOP="/usr/share/applications/binary-link-armor.desktop"

if [[ $EUID -ne 0 ]]; then
    echo "Run this uninstaller as root:"
    echo "  sudo ./uninstall.sh"
    exit 1
fi

rm -rf "$APP_DIR"
rm -f "$HELPER"
rm -f "$POLICY"
rm -f "$DESKTOP"

echo "Binary Link Armor uninstalled."
echo "User data in ~/.local/share/binary-link-armor was not removed."
