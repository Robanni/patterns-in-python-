from nicegui import ui
import httpx

from app.ui.global_ui import global_header

API_URL = "http://localhost:8000/api/builder"


def setup_builder_ui():
    @ui.page("/builder")
    def builder_page():
        global_header()
        ui.label("🛠️ Builder Pattern Simulator").classes("text-2xl font-bold")

        # --- Переключатель напитков ---
        drink_type = ui.select(["coffee", "tea"], value="coffee", label="Тип напитка")

        # --- Контейнер для кофе ---
        with ui.column().classes("gap-2") as coffee_form:
            coffee_name = ui.input("Название", value="Custom Coffee")
            shots = ui.number("Шоты", value=1, min=1, max=5)
            milk = ui.select(
                ["regular", "soy", "oat", "almond"],
                value="regular",
                label="Молоко",
            )
            syrups = ui.select(
                ["vanilla", "caramel", "hazelnut"],
                multiple=True,
                label="Сиропы",
            )
            foam = ui.checkbox("Добавить пенку?")

        # --- Контейнер для чая ---
        with ui.column().classes("gap-2 hidden") as tea_form:
            tea_name = ui.input("Название", value="Custom Tea")
            tea_type = ui.select(
                ["black", "green", "herbal"],
                value="black",
                label="Тип чая",
            )
            lemon = ui.checkbox("Добавить лимон?")
            sugar = ui.checkbox("Добавить сахар?")

        # --- Логика переключения форм ---
        def toggle_forms(e):
            if drink_type.value == "coffee":
                coffee_form.classes(remove="hidden")
                tea_form.classes("hidden")
            else:
                tea_form.classes(remove="hidden")
                coffee_form.classes("hidden")

        drink_type.on_value_change(toggle_forms)

        # --- Кнопка заказа ---
        async def order_drink():
            if drink_type.value == "coffee":
                payload = {
                    "name": coffee_name.value,
                    "shots": shots.value,
                    "milk": milk.value,
                    "syrups": syrups.value,
                    "foam": foam.value,
                }
            else:
                payload = {
                    "name": tea_name.value,
                    "tea_type": tea_type.value,
                    "lemon": lemon.value,
                    "sugar": sugar.value,
                }

            async with httpx.AsyncClient() as client:
                response = await client.post(
                    f"{API_URL}/order/{drink_type.value}", json=payload
                )
                data = response.json()
            ui.notify(data["message"])

        ui.button("🚀 Сделать заказ", on_click=order_drink)
