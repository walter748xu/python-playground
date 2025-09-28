import flet as ft

class AppView:
    def __init__(self, presenter):
        self.presenter = presenter
        self.content = ft.Column()
        self.error_dialog = ft.AlertDialog(
            modal=True,
            title=ft.Text("Invalid Input"),
            content=ft.Text("Reserved word entered. Please try again."),
            actions=[ft.TextButton("OK", on_click=self.presenter.on_dialog_ok)],
        )

    def build(self, page):
        self.page = page
        page.title = "Editable String Demo"
        page.theme_mode = "light"
        page.add(self.content)
        page.overlay.append(self.error_dialog)
        self.update_content()
        page.on_dialog_result = self.presenter.on_dialog_ok

    def update_content(self):
        self.content.controls.clear()
        if not self.presenter.model.editing:
            self.content.controls.append(
                ft.Row([
                    ft.Text(self.presenter.model.value, size=24),
                    ft.IconButton(icon="edit", on_click=self.presenter.on_edit),
                ])
            )
        else:
            tf = ft.TextField(
                value="",
                hint_text=self.presenter.model.value,
                color="#333333",
                autofocus=True,
                on_submit=self.presenter.on_submit,
            )
            self.content.controls.append(tf)
            self.page.update()
            tf.focus()
            tf.cursor_position = 0
        self.page.update()

    def show_error(self):
        self.page.dialog = self.error_dialog
        self.error_dialog.open = True
        self.page.update()
