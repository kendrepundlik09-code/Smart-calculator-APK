from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
import ast
import operator as op

class CalculatorApp(App):

    def calculate(self, expression):
        operators = {
            ast.Add: op.add,
            ast.Sub: op.sub,
            ast.Mult: op.mul,
            ast.Div: op.truediv,
            ast.Pow: op.pow,
            ast.USub: op.neg
        }

        def solve(node):
            if isinstance(node, ast.Constant):
                return node.value
            if isinstance(node, ast.BinOp):
                return operators[type(node.op)](
                    solve(node.left),
                    solve(node.right))
            if isinstance(node, ast.UnaryOp):
                return operators[type(node.op)](
                    solve(node.operand))
            raise ValueError()

        if len(expression) > 80 or "**" in expression:
            raise ValueError()

        return solve(ast.parse(expression, mode="eval").body)

    def press(self, button):
        value = button.text

        if value == "AC":
            self.expression = ""
            self.display.text = "0"
            self.history.text = "History"

        elif value == "DEL":
            self.expression = self.expression[:-1]
            self.display.text = self.expression or "0"

        elif value == "=":
            try:
                old = self.expression
                result = self.calculate(old)
                self.expression = str(result)
                self.history.text = old + " = " + str(result)
                self.display.text = self.expression
            except:
                self.expression = ""
                self.display.text = "Error"

        elif value == "%":
            try:
                result = self.calculate(self.expression) / 100
                self.expression = str(result)
                self.display.text = self.expression
            except:
                self.display.text = "Error"
                self.expression = ""

        else:
            self.expression += value
            self.display.text = self.expression

    def build(self):
        self.expression = ""

        root = BoxLayout(
            orientation="vertical",
            padding=15,
            spacing=10
        )

        root.add_widget(Label(
            text="SMART CALCULATOR",
            font_size="25sp",
            bold=True,
            color=(0, 1, 0.7, 1),
            size_hint_y=0.15
        ))

        self.history = Label(
            text="History",
            font_size="18sp",
            color=(0.6, 0.6, 0.6, 1),
            size_hint_y=0.12
        )
        root.add_widget(self.history)

        self.display = Label(
            text="0",
            font_size="38sp",
            color=(1, 1, 1, 1),
            size_hint_y=0.23
        )
        root.add_widget(self.display)

        grid = GridLayout(
            cols=4,
            spacing=8,
            size_hint_y=0.50
        )

        buttons = [
            "AC", "DEL", "%", "/",
            "7", "8", "9", "*",
            "4", "5", "6", "-",
            "1", "2", "3", "+",
            "00", "0", ".", "="
        ]

        for value in buttons:
            if value == "=":
                color = (0, 0.75, 0.5, 1)
            elif value in ["AC", "DEL"]:
                color = (0.8, 0.2, 0.3, 1)
            elif value in ["%", "/", "*", "-", "+"]:
                color = (0.15, 0.4, 0.65, 1)
            else:
                color = (0.18, 0.18, 0.22, 1)

            button = Button(
                text=value,
                font_size="24sp",
                background_normal="",
                background_color=color
            )

            button.bind(on_press=self.press)
            grid.add_widget(button)

        root.add_widget(grid)
        return root


CalculatorApp().run()
