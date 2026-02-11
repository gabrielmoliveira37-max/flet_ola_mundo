import flet as ft 

def main(page: ft.Page):
    page.title = "Meu Primerio app Flet"
    page.bgcolor = "green"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.add(
        ft.Text(value="Gabriel"),
        ft.ElevatedButton("Clique aqui")
    )

ft.run(main)