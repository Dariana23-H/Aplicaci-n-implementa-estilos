import flet as ft

def main(page: ft.Page):
    page.title = "Flet - estilos"
    page.window.min_width = 900
    page.window.min_height = 600

    # Estilo para texto1 - Azul oscuro con fondo amarillo
    estilo_texto1 = ft.TextStyle(
        bgcolor="#f6e7af",
        color="#2856b3",
        weight=ft.FontWeight.BOLD,
        font_family="Arial",
        size=28
    )

    # Estilo para texto2 - Verde con fondo rosa
    estilo_texto2 = ft.TextStyle(
        bgcolor="#ffd6d6",
        color="#2e7d32",
        weight=ft.FontWeight.W_600,
        font_family="Verdana",
        size=24,
        italic=True
    )

    # Estilo para texto3 - Morado con fondo verde claro
    estilo_texto3 = ft.TextStyle(
        bgcolor="#d4f1c0",
        color="#6a1b9a",
        weight=ft.FontWeight.BOLD,
        font_family="Courier New",
        size=32
    )

    # Crear los textos con sus estilos
    texto1 = ft.Text("Arriba", style=estilo_texto1)
    texto2 = ft.Text("Medio", style=estilo_texto2)
    texto3 = ft.Text("Abajo", style=estilo_texto3)

    page.add(texto1, texto2, texto3)

ft.app(target=main)