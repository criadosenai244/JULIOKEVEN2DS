import flet as ft


def main(page: ft.Page):
  page.title = "inscrições"
  page.window.width = 400
  page.window.height = 700

  campo_nome = ft.TextField(label="Nome")
  campo_curso = ft.TextField(label="Curso")
  aviso = ft.Text(color=ft.Colors.RED)
  total = ft.Text("Inscritos: 0", weight=ft.FontWeight.BOLD)
  inscritos = []

  def inscrever(e):
    if campo_nome.value == "" or campo_curso.value == "":
      aviso.value = "Preencha Nome e Curso!!!!!"
      page.update()
      return

    aviso.value = ""
    inscritos.append(campo_nome.value)
    total.value = "Inscritos: " + str(len(inscritos))
    page.add(ft.Text(campo_nome.value + "-" + campo_curso.value))
    campo_nome.value = ""
    campo_curso.value = ""
    page.update()

  page.add(
      campo_nome,
      campo_curso,
      ft.ElevatedButton("Inscrever", on_click=inscrever),
      aviso,
      total,
  )


ft.app(main)
