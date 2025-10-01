
import flet as ft

# Model
class AppModel:
    def __init__(self):
        self.display_value = "Hello, world!"
        self.value = self.display_value
        self.editing = False
        self.reserved_words = {"Monday", "Tuesday"}

# View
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

# Presenter
class AppPresenter:
    def __init__(self, page):
        self.model = AppModel()
        self.view = AppView(self)
        self.view.build(page)

    def on_edit(self, e):
        self.model.editing = True
        self.view.update_content()

    def on_submit(self, e):
        input_value = e.control.value
        if input_value in self.model.reserved_words:
            self.view.show_error()
        else:
            self.model.value = input_value if input_value else self.model.value
            self.model.editing = False
            self.view.update_content()

    def on_dialog_ok(self, e):
        self.view.error_dialog.open = False
        self.view.page.dialog = None
        self.model.editing = True
        self.view.update_content()

def main(page: ft.Page):
    AppPresenter(page)

if __name__ == "__main__":
    ft.app(target=main)
