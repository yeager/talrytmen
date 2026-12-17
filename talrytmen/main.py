import gi
gi.require_version('Gtk', '4.0')
gi.require_version('Adw', '1')
from gi.repository import Gtk, Adw, GLib, Gdk, Gio
import gettext, locale, os, json, random

__version__ = "0.1.1"
APP_ID = "se.danielnylander.talrytmen"
LOCALE_DIR = os.path.join(os.path.dirname(__file__), '..', '..', 'share', 'locale')
if not os.path.isdir(LOCALE_DIR): LOCALE_DIR = "/usr/share/locale"
try:
    locale.bindtextdomain(APP_ID, LOCALE_DIR)
    gettext.bindtextdomain(APP_ID, LOCALE_DIR)
    gettext.textdomain(APP_ID)
except Exception: pass
_ = gettext.gettext
def N_(s): return s


class MainWindow(Adw.ApplicationWindow):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.set_title(_('Speech Rhythm'))
        self.set_default_size(600, 700)
        self._config_dir = os.path.join(GLib.get_user_config_dir(), 'talrytmen')
        os.makedirs(self._config_dir, exist_ok=True)
        self._data = self._load_data()
        self._egg_clicks = 0
        self._egg_timer = None

        header = Adw.HeaderBar()
        app_btn = Gtk.Button()
        app_btn.set_icon_name("se.danielnylander.talrytmen")
        app_btn.add_css_class("flat")
        app_btn.set_tooltip_text(_('Speech Rhythm'))
        app_btn.connect("clicked", self._on_icon_clicked)
        header.pack_start(app_btn)
        menu_btn = Gtk.MenuButton(icon_name='open-menu-symbolic')
        menu = Gio.Menu()
        menu.append(_('About'), 'app.about')
        menu_btn.set_menu_model(menu)
        header.pack_end(menu_btn)

        main = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
        main.append(header)

        banner = Adw.Banner()
        banner.set_title(_('Welcome to Speech Rhythm! Tap an activity to begin.'))
        banner.set_revealed(True)
        banner.set_button_label(_('Got it'))
        banner.connect('button-clicked', lambda b: b.set_revealed(False))
        main.append(banner)

        title = Gtk.Label(label=_('Speech Rhythm'))
        title.add_css_class('title-1')
        title.set_margin_top(24)
        main.append(title)

        subtitle = Gtk.Label(label=_('Speech rhythm and prosody training for verbal dyspraxia'))
        subtitle.add_css_class('dim-label')
        subtitle.set_wrap(True)
        subtitle.set_margin_start(16)
        subtitle.set_margin_end(16)
        main.append(subtitle)

        scroll = Gtk.ScrolledWindow()
        scroll.set_vexpand(True)
        content = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=12)
        content.set_margin_top(24)
        content.set_margin_start(16)
        content.set_margin_end(16)
        content.set_margin_bottom(16)
        self._build_ui(content)
        scroll.set_child(content)
        main.append(scroll)

        css = Gtk.CssProvider()
        css.load_from_string(b"""
            .title-1 { font-size: 28px; font-weight: 800; }
            .title-2 { font-size: 24px; font-weight: 700; }
            .big-text { font-size: 20px; }
            .activity-card { padding: 16px; border-radius: 12px; }
            label { font-size: 16px; }
        """)
        Gtk.StyleContext.add_provider_for_display(
            Gdk.Display.get_default(), css,
            Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION
        )
        self.set_content(main)

    def _build_ui(self, container):
        activities = [
            {"title": _("Practice"), "subtitle": _("Start a practice session"), "icon": "media-playback-start-symbolic"},
            {"title": _("Progress"), "subtitle": _("View your progress"), "icon": "document-open-recent-symbolic"},
            {"title": _("Settings"), "subtitle": _("Adjust difficulty and preferences"), "icon": "preferences-system-symbolic"},
        ]
        for act in activities:
            card = Adw.ActionRow()
            card.set_title(act["title"])
            card.set_subtitle(act.get("subtitle", ""))
            card.add_css_class("activity-card")
            card.set_activatable(True)
            icon = Gtk.Image.new_from_icon_name(act.get("icon", "media-playback-start-symbolic"))
            icon.set_pixel_size(32)
            card.add_prefix(icon)
            group = Adw.PreferencesGroup()
            group.add(card)
            container.append(group)

    def _load_data(self):
        path = os.path.join(self._config_dir, 'data.json')
        try:
            with open(path) as f: return json.load(f)
        except Exception: return {}

    def _save_data(self):
        path = os.path.join(self._config_dir, 'data.json')
        with open(path, 'w') as f: json.dump(self._data, f, indent=2)

    def _on_icon_clicked(self, btn):
        self._egg_clicks += 1
        if self._egg_timer: GLib.source_remove(self._egg_timer)
        if self._egg_clicks >= 5:
            self._egg_clicks = 0
            dlg = Adw.AlertDialog()
            dlg.set_heading("🎉")
            dlg.set_body(_("You found a secret! Keep practicing!"))
            dlg.add_response("ok", _("OK"))
            dlg.present(self)
        else:
            self._egg_timer = GLib.timeout_add(2000, self._reset_egg)

    def _reset_egg(self):
        self._egg_clicks = 0
        return False


class App(Adw.Application):
    def __init__(self):
        super().__init__(application_id=APP_ID)
        self.connect("activate", self._on_activate)
        about_action = Gio.SimpleAction.new("about", None)
        about_action.connect("activate", self._on_about)
        self.add_action(about_action)

    def _on_activate(self, app):
        win = MainWindow(application=app)
        win.present()

    def _on_about(self, action, param):
        about = Adw.AboutDialog()
        about.set_application_name(_('Speech Rhythm'))
        about.set_version(__version__)
        about.set_developer_name("Daniel Nylander")
        about.set_license_type(Gtk.License.GPL_3_0)
        about.set_website("https://github.com/yeager/talrytmen")
        about.set_application_icon(APP_ID)
        about.present(self.get_active_window())


def main():
    app = App()
    app.run(None)

if __name__ == "__main__":
    main()
