import sys
from PyQt6.QtWidgets import QApplication
from controller import CalculatorController


def main():

    app = QApplication(sys.argv)

    controller = CalculatorController()
    controller.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()