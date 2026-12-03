import flet as ft

def main(page: ft.Page):
    page.title = "Perfil"
    page.window.width = 400
    page.window.height = 700

    cartao = ft.Container(
        content=ft.Column([
            ft.Text("Fulano de Tal", size=22, weight=ft.FontWeight.BOLD),
            ft.Text("Desenvolvimento de Sistemas"),
            ft.Row([ft.Icon(ft.Icons.EMAIL), ft.Text("fulaninho@gmail.com")]),
            ft.Row([ft.Icon(ft.Icons.PHONE), ft.Text("61 9999-9999")]),
        ]),
        bgcolor=ft.Colors.BLUE_500,
        padding=20,
        border_radius=10,
    )
    page.add(cartao)

ft.run(main)