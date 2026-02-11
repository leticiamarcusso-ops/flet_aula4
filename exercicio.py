import flet as ft

def main(page: ft.Page):
     page.bgcolor="brown"
     def mostrar_mensagem(e):
      page.add(ft.Text("Eu vou entrar na loud."))

     page.add(
          ft.Text(
            "Olá! Meu nome é Leticia!"),
          ft.Image(
               src="images/freefire.jpg",
               height=200
          ),
          ft.Button(
               content="Clique aqui",
               on_click=mostrar_mensagem,
               bgcolor="black",
               color="white"

          )
          
     )
          
 

ft.app(main)