import flet as ft 

def main(page: ft.Page):

    page.window.min_width = 1280
    page.window.min_height = 720
    page.window.max_width = 1920
    page.window.max_height = 1040
    page.window.resizable = False
    page.window.center()

    def add_task(e):
        print(new_task.value)

    new_task = ft.TextField(hint_text='insira uma tarefa')
    new_button = ft.FloatingActionButton(icon=ft.Icons.ADD, on_click=add_task)

    page.add(new_task, new_button)

ft.app(target=main)
