#!/usr/bin/env bash
set -euo pipefail

APP_DIR="/opt/binary-link-armor"
HELPER_SRC="binary-link-armor-helper"
HELPER_DST="/usr/libexec/binary-link-armor-helper"
POLICY_SRC="io.github.valeanima.binarylinkarmor.policy"
POLICY_DST="/usr/share/polkit-1/actions/io.github.valeanima.binarylinkarmor.policy"
DESKTOP_SRC="binary-link-armor.desktop"
DESKTOP_DST="/usr/share/applications/binary-link-armor.desktop"

if [[ $EUID -ne 0 ]]; then
    echo "Run this installer as root:"
    echo "  sudo ./install.sh"
    exit 1
fi

for command in python3 wg wg-quick ip; do
    if ! command -v "$command" >/dev/null 2>&1; then
        echo "Required command not found: $command"
        exit 1
    fi
done

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

for file in \
    "$SCRIPT_DIR/bla.py" \
    "$SCRIPT_DIR/requirements.txt" \
    "$SCRIPT_DIR/$HELPER_SRC" \
    "$SCRIPT_DIR/$POLICY_SRC" \
    "$SCRIPT_DIR/$DESKTOP_SRC"
do
    if [[ ! -e "$file" ]]; then
        echo "Required file not found: $file"
        exit 1
    fi
done

echo "Installing Binary Link Armor..."

rm -rf "$APP_DIR"
mkdir -p "$APP_DIR"

cp -a \
    "$SCRIPT_DIR/bla.py" \
    "$SCRIPT_DIR/wireguard_gui" \
    "$SCRIPT_DIR/assets" \
    "$SCRIPT_DIR/requirements.txt" \
    "$APP_DIR/"

python3 -m venv "$APP_DIR/.venv"

"$APP_DIR/.venv/bin/pip" install --upgrade pip
"$APP_DIR/.venv/bin/pip" install -r "$APP_DIR/requirements.txt"

install -o root -g root -m 0755 \
    "$SCRIPT_DIR/$HELPER_SRC" \
    "$HELPER_DST"

install -o root -g root -m 0644 \
    "$SCRIPT_DIR/$POLICY_SRC" \
    "$POLICY_DST"

install -o root -g root -m 0644 \
    "$SCRIPT_DIR/$DESKTOP_SRC" \
    "$DESKTOP_DST"

if command -v update-desktop-database >/dev/null 2>&1; then
    update-desktop-database /usr/share/applications >/dev/null 2>&1 || true
fi

echo
echo "Binary Link Armor installed successfully."
echo
echo "Launch it from the application menu or run:"
echo "  $APP_DIR/.venv/bin/python $APP_DIR/bla.py"
