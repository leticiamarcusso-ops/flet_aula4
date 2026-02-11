import flet as ft

def main(page: ft.Page):
    page.title = "Meu app"
    page.add(
        ft.Text(
            " Ola, Bem-Vindo ao meu app!" ,
                size=24,
                weight=ft.FontWeight.W_600,
                color="purple",
                font_family="Segoe"
        ),
        ft.Text("Eu me chamo Leticia."),
        ft.Button(
            content="Botao ativado"
        ),
        ft.Button(
            content="Botao desativado",
            disabled=True
        ),
        ft.Button(
            content="Botao colorido",
            bgcolor="blue",
            color="white"
        ),
        ft.Image(
            src="https://www.sp.senai.br/images/senai.svg",
            width=150,
            height=150
        )
    )


ft.app(main)