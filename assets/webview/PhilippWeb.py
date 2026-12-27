import webview
from webview.menu import Menu, MenuAction, MenuSeparator

START_URL = 'https://philippweb.vercel.app'

# Funktionen für die Menü-Buttons
def reload_page():
    window = webview.active_window()
    if window:
        window.evaluate_js('location.reload()')

def exit_app():
    window = webview.active_window()
    if window:
        window.destroy()

def go_to_philippweb():
    window = webview.active_window()
    if window:
        window.load_url(START_URL)

# Menüleiste aufbauen
menu_items = [
    Menu('Datei', [
        MenuAction('Reload', reload_page),
        MenuSeparator(),
        MenuAction('Exit', exit_app)
    ]),
    Menu('Options', [
        MenuAction('PhilippWeb', go_to_philippweb)
    ])
]

# Fenster erstellen und Website laden
webview.create_window('PhilippWeb', START_URL)

# App mit Menüleiste starten
webview.start(menu=menu_items)
