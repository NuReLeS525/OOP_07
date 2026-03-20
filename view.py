from PyQt6.QtWidgets import QWidget, QVBoxLayout, QGridLayout, QPushButton, QLineEdit
from PyQt6.QtCore import Qt


class CalculatorView(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("MVC Calculator")
        self.setFixedSize(420, 640)

        self.layout = QVBoxLayout()

        self.display = QLineEdit()
        self.display.setReadOnly(True)
        self.display.setAlignment(Qt.AlignmentFlag.AlignRight)
        self.display.setFixedHeight(80)

        self.layout.addWidget(self.display)

        self.grid = QGridLayout()

        self.buttons = {}

        labels = [
            ["C", "⌫", "(", ")"],
            ["7", "8", "9", "/"],
            ["4", "5", "6", "*"],
            ["1", "2", "3", "-"],
            ["0", ".", "=", "+"],
        ]

        for r, row in enumerate(labels):
            for c, label in enumerate(row):

                btn = QPushButton(label)
                btn.setFixedSize(80, 60)

                self.grid.addWidget(btn, r, c)

                self.buttons[label] = btn

        self.layout.addLayout(self.grid)
        self.setLayout(self.layout)