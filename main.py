import flet as ft

def main(page: ft.Page):
    page.title = "Registro de Participantes"
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    nombre = ft.TextField(label="Nombre Completo")
    email = ft.TextField(label="Correo Electronico")

    taller = ft.Dropdown(
        label="Taller de interes",
        width=400,
        options=[
            ft.dropdown.Option("Python para Principiantes"),
            ft.dropdown.Option("Flet Intermedio"),
            ft.dropdown.Option("Análisis de Datos con Pandas"),
        ]
    )

    modalidad_pago = ft.RadioGroup(
        value="Pago completo",
        content=ft.Column([
            ft.Radio(value="Pago Completo", label="Pago Completo"),
        ft.Radio(value="Pago por cuotas", label="Pago por cuotas"),
        ])
    )

    requiere_portatil = ft.Checkbox(
        label="Requiere computadora portátil",
        value=False
    )

    texto_nivel = ft.Text("Nivel: 1")

    def cambiar_slider(e):
        texto_nivel.value = f"Nivel: {int(slider.value)}"
        page.update()

    slider = ft.Slider(
        min=1,
        max=5,
        divisions=4,
        value=1,
        label="{value}",
        on_change=cambiar_slider
    )
    resumen = ft.Text(
        value="",
        size=16,
        color=ft.colors.BLUE_900
    )
    def mostrar_resumen(e):
        portatil = "Sí" if requiere_portatil.value else "No"

        resumen.value = (

            f"Nombre: {nombre.value}"
            f"Email: {email.value}"
            f"Taller: {taller.value}"
            f"Pago: {modalidad_pago.value}"
            f"Requiere Portátil: {portatil}"
            f"Nivel de Experiencia: {int(slider.value)}"
        )
    page.update()

    boton = ft.ElevatedButton(
        "Mostrar Ficha del Participante",
        bgcolor=ft.colors.GREEN_400,
        color="white",
        on_click=mostrar_resumen
    )

    titulo = ft.Text(
        "Registro de Participantes",
        size=30,
        weight="bold",
        text_align="center"
    )

    page.add(
        titulo,
        nombre,
        email,
        taller,
        ft.Text("Modalidad de pago:"),
        modalidad_pago,
        requiere_portatil,
        texto_nivel,
        slider,
        boton,
        resumen
    )

ft.app(target=main)

