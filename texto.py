import flet as ft

def main (page: ft.Page):

    nome = ft.TextField(
    	label="Nome Completo",
    	hint_text="Digite seu nome",
    	width=350
    )
    
    ativo = ft.Checkbox(label="Produto ativo", value=True)
    status = ft.Switch(
        label = "Receber notificações",
        value=True
    )
    categoria = ft.Dropdown (
        label="Categoria",
        width=300,
        options=[
            ft.DropdownOption(key="Information"),
            ft.DropdownOption(key="Eletrônicos"),
            ft.DropdownOption(key="Móveis")
        ]
    )

    page.add(
     ft.Text("Sistemas de vendas",size=30,
        weight=ft.FontWeight.BOLD,
        color=ft.Colors.BLUE
    ),
     
    nome,
    
    ft.Button(
        content = "cadastrar",
        icon = ft.Icons.SAVE),
    
    ft.FilledButton("Salvar"),
    ft.OutlinedButton("Cancelar"),
    ft.TextButton("Visualizar"),
    ft.IconButton(icon=ft.Icons.DELETE),
    ativo,
    status,
    categoria
    
    )
    
ft.run(main)
