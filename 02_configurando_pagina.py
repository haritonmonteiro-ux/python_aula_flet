import flet as ft 


def main(page: ft.Page):
    page.title = "Configuração de pagina"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.padding = 30
    page.spacing = 20
    page.bgcolor = ft.Colors.GREY_100
    page.window.width = 900
    page.window.height = 600
    
    page.add(
        ft.Text ("Aprendendo Flet Com o Melhor Professor", size=30,
                weight = ft.FontWeight.BOLD,
                color = ft.Colors.BLUE),
        ft.Text("Desenvolvimento de interface com python e me preparando para o curso de MySQL")
             
        )
    
    
ft.run(main)   