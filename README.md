# Speech Rhythm (Talrytmen)

Speech rhythm and prosody training for verbal dyspraxia

GTK4/Adwaita app for children with speech/verbal dyspraxia (CAS/DTTC).

## Features
- Big text (min 16px body, 24px+ headers)
- High contrast
- ARASAAC integration
- i18n (11 languages)
- Part of [Autismappar](https://autismappar.se)

## License
GPL-3.0-or-later

## Desktop icon installation

The application ships its own scalable desktop icon. Its desktop launchers and matching icon names, including compatibility aliases,
are declared in the Python package metadata.
To install only these assets for an existing local installation:

```sh
PREFIX="$HOME/.local" sh scripts/install-desktop-assets.sh
gtk-update-icon-cache -f -t "$HOME/.local/share/icons/hicolor"
update-desktop-database "$HOME/.local/share/applications"
```

Package builders can use `DESTDIR="$package_root" PREFIX=/usr` with the same
installer. No application binaries or user settings are changed by this script.
