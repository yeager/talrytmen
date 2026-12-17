#!/bin/sh
# Install desktop launchers and matching icons into a prefix or package root.
set -eu
root=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
destination="${DESTDIR:-}${PREFIX:-/usr/local}"
install -Dm644 "$root/data/icons/se.danielnylander.talrytmen.svg" "$destination/share/icons/hicolor/scalable/apps/se.danielnylander.talrytmen.svg"
install -Dm644 "$root/data/se.danielnylander.talrytmen.desktop" "$destination/share/applications/se.danielnylander.talrytmen.desktop"
