import flet as ft


def main(page: ft.Page):
    """Configura a página principal e exibe o cartão de produto da loja virtual."""
    page.title = "Loja Virtual - Produto"
    page.window.width = 400
    page.window.height = 500

    def comprar_produto(e):
        """Exibe uma notificação SnackBar confirmando a adição do produto ao carrinho."""
        page.show_dialog(
            ft.SnackBar(
                content=ft.Text("Produto adicionado ao carrinho."),
            )
        )

    cartao_produto = ft.Container(
        content=ft.Column(
            [
                ft.Text(
                    "Fone de Ouvido Bluetooth",
                    size=22,
                    weight=ft.FontWeight.BOLD,
                    color=ft.Colors.WHITE,
                ),
                ft.Text(
                    "R$ 199,90",
                    size=18,
                    color=ft.Colors.LIGHT_GREEN_ACCENT,
                ),
                ft.Row(
                    [
                        ft.Icon(ft.Icons.STAR, color=ft.Colors.AMBER),
                        ft.Text("4,8", color=ft.Colors.WHITE),
                    ]
                ),
                ft.Button(
                    "Comprar",
                    on_click=comprar_produto,
                ),
            ],
            spacing=10,
        ),
        bgcolor=ft.Colors.INDIGO_700,
        padding=20,
        border_radius=12,
    )

    page.add(cartao_produto)


ft.run(main)