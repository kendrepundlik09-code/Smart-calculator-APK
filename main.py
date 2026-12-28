from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput


class Calculator(App):
    def build(self):
        layout = BoxLayout(
            orientation="vertical",
            padding=12,
            spacing=8
        )

        self.display = TextInput(
            text="",
            multiline=False,
            font_size=40,
            readonly=True
        )
        layout.add_widget(self.display)

        buttons = [
            ["7", "8", "9", "/"],
            ["4", "5", "6", "*"],
            ["1", "2", "3", "-"],
            ["C", "0", "=", "+"]
        ]

        for row in buttons:
            row_layout = BoxLayout(spacing=5)

            for value in row:
                button = Button(
                    text=value,
                    font_size=30
                )
                button.bind(on_press=self.calculate)
                row_layout.add_widget(button)

            layout.add_widget(row_layout)

        return layout

    def calculate(self, button):
        value = button.text

        if value == "C":
            self.display.text = ""

        elif value == "=":
            try:
                self.display.text = str(
                    eval(self.display.text, {"__builtins__": {}})
                )
            except Exception:
                self.display.text = "Error"

        else:
            if self.display.text == "Error":
                self.display.text = ""
            self.display.text += value


if __name__ == "__main__":
    Calculator().run()
