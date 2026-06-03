import sys
from PyQt5 import QtWidgets
from ui_calc import Ui_MainWindow

class Calculator(QtWidgets.QMainWindow):
    def __init__(self):
        super(Calculator, self).__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Калькулятор")
        self.ui.pushButton_0.clicked.connect(lambda: self.add_digit('0'))
        self.ui.pushButton_1.clicked.connect(lambda: self.add_digit('1'))
        self.ui.pushButton_2.clicked.connect(lambda: self.add_digit('2'))
        self.ui.pushButton_3.clicked.connect(lambda: self.add_digit('3'))
        self.ui.pushButton_4.clicked.connect(lambda: self.add_digit('4'))
        self.ui.pushButton_5.clicked.connect(lambda: self.add_digit('5'))
        self.ui.pushButton_6.clicked.connect(lambda: self.add_digit('6'))
        self.ui.pushButton_7.clicked.connect(lambda: self.add_digit('7'))
        self.ui.pushButton_8.clicked.connect(lambda: self.add_digit('8'))
        self.ui.pushButton_9.clicked.connect(lambda: self.add_digit('9'))

        self.ui.pushButton_plus.clicked.connect(lambda: self.add_operation('+'))
        self.ui.pushButton_minus.clicked.connect(lambda: self.add_operation('-'))
        self.ui.pushButton_mult.clicked.connect(lambda: self.add_operation('*'))
        self.ui.pushButton_del.clicked.connect(lambda: self.add_operation('%'))

        self.ui.pushButton_eq.clicked.connect(self.calculate)
        self.ui.label.setText("0")

    def add_digit(self, digit):
        text = self.ui.label.text()
        if text == "0" or text == "Ошибка":
            self.ui.label.setText(digit)
        else:
            self.ui.label.setText(text + digit)

    def add_operation(self, op):
        text = self.ui.label.text()
        if text and text[-1] not in '+-*%':
            self.ui.label.setText(text + op)

    def calculate(self):
        try:
            expression = self.ui.label.text()
            result = eval(expression)
            self.ui.label.setText(str(result))
        except:
            self.ui.label.setText("Ошибка")

if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    window = Calculator()
    window.show()
    sys.exit(app.exec_())