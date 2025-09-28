from model.main_model import AppModel
from view.main_view import AppView
import flet as ft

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

ft.app(target=main)
