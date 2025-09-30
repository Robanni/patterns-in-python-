from nicegui import ui

from .builder_ui import setup_builder_ui
from .fm_ui import setup_fm_ui
from .af_ui import setup_af_ui


def setup_ui(app):
    setup_fm_ui()
    setup_af_ui()
    setup_builder_ui()

    @ui.page("/")
    def index():
        ui.label("☕ Coffee Shop Simulator").classes("text-2xl font-bold")
        ui.button("Factory Method", on_click=lambda: ui.navigate.to("/fm"))
        ui.button("Abstract Factory", on_click=lambda: ui.navigate.to("/af"))
        ui.button("Builder Pattern", on_click=lambda: ui.navigate.to("/builder"))

    ui.run_with(app, title="Patterns in Python - Coffee Shop Simulator", favicon="☕")
