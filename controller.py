from model import Calculator
from view import CalculatorView


class CalculatorController:

    def __init__(self):

        self.model = Calculator()
        self.view = CalculatorView()

        self.char_buttons = set("0123456789.+-*/()")

        self._connect_buttons()

    def _connect_buttons(self):

        for label, button in self.view.buttons.items():
            button.clicked.connect(lambda checked, l=label: self.handle(l))

    def handle(self, label):

        if label == "C":
            self.model.clear()

        elif label == "⌫":
            self.model.remove_last()

        elif label == "=":

            result = self.model.calculate()

            if isinstance(result, (int, float)):
                self.model.expression = str(result)
            else:
                self.view.display.setText(result)
                return

        elif label in self.char_buttons:

            self.model.add(label)

        self.view.display.setText(self.model.get_expression())

    def show(self):
        self.view.show()