import flet as ft

def main(page: ft.Page):
    page.title = "Lista de Tarefas"
    page.window.width = 400
    page.window.height = 700

    titulo = ft.Text("Minhas tarefas", size=26, weight=ft.FontWeight.BOLD)
    campo_tarefa = ft.TextField(label="Nova Tarefa", expand=True)
    campo_prioridade = ft.Dropdown(
        label="Prioridade",
        width=150,
        options=[
            ft.DropdownOption("Alta"),
            ft.DropdownOption("Média"),
            ft.DropdownOption("Baixa"),
        ],
    )
    lista = ft.ListView(expand=True, spacing=5)
    contador = ft.Text("Tarefas: 0")

    def atualizar_contador():
        contador.value == "Tarefas:" + str(len(lista.controls))

    def criar_item(texto):
        linha = ft.Row()

        def excluir(e):
            lista.controls.remove(linha)
            atualizar_contador()
            page.update()

        linha.controls = [
            ft.Checkbox(label=texto, expand=True),
            ft.IconButton(ft.Icons.DELETE, icon_color=ft.Colors.RED, on_click=excluir),
        ]
        return linha

    def adicionar(e):
        if campo_tarefa.value == "" or campo_prioridade.value is None:
            page.show_dialog(ft.SnackBar(ft.Text("Preencha a tarefa e a prioridade")))
            return
        texto = campo_tarefa.value + "(" + campo_prioridade.value + ")"
        lista.controls.append(criar_item(texto))
        campo_tarefa.value = ""
        atualizar_contador()
        page.update()

    page.add(
        titulo,
        ft.Row([campo_tarefa, campo_prioridade]),
        ft.Button("Adicionar", on_click=adicionar),
        lista,
    )
ft.run(main)