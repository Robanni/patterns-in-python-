from nicegui import ui
import httpx

from app.ui.global_ui import global_header

API_URL = "http://localhost:8000/api"


def setup_fm_ui():
    @ui.page("/fm")
    def fm_page():
        global_header()
        ui.label("☕ Factory Method Simulator").classes("text-2xl font-bold")

        with ui.row():
            for drink in ["espresso", "cappuccino", "tea"]:
                ui.button(drink.title(), on_click=lambda d=drink: order_drink(d))

        async def order_drink(drink_name: str):
            async with httpx.AsyncClient() as client:
                response = await client.post(f"{API_URL}/order/{drink_name}")
                data = response.json()
            ui.notify(data["message"])
