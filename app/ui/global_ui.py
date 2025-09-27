from nicegui import ui


def global_header():
    with ui.row().style(
        "position: fixed; top: 0; right: 0; width: 100%; justify-content: flex-end; padding: 10px; z-index: 1000;"
    ):
        ui.button("🏠 Home", on_click=lambda: ui.navigate.to("/"))
