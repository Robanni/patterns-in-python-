from nicegui import ui
import httpx

from app.ui.global_ui import global_header

API_URL = "http://localhost:8000/api"


def setup_af_ui():
    @ui.page("/af")
    def af_page():
        global_header()
        shop_type_selector = ui.select(
            options=["italian", "english"],
            value="italian",
            label="Select coffee shop type",
        )
        menu_list = ui.column()

        async def load_menu():
            menu_list.clear()
            async with httpx.AsyncClient() as client:
                # используем .value для выбранного элемента
                response = await client.get(
                    f"{API_URL}/menu/{shop_type_selector.value}"
                )
                data = response.json()

            # добавляем кнопки внутри контекста menu_list
            with menu_list:
                for b in data["beverages"]:
                    # сохраняем текущее значение b через lambda b=b
                    ui.button(
                        f"{b['name']} ({b['type']})",
                        on_click=lambda b=b: order_drink(b["name"]),
                    )

        async def order_drink(drink_name: str):
            async with httpx.AsyncClient() as client:
                response = await client.post(f"{API_URL}/order/{drink_name.lower()}")
                data = response.json()
            ui.notify(data["message"])

        ui.button("Загрузить меню", on_click=load_menu)
        ui.timer(0.1, load_menu, once=True)
