from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QRadioButton

app = QApplication([])

oyna = QWidget()
oyna.setWindowTitle("Fon rangi")

layout = QVBoxLayout()

red = QRadioButton("Qizil")
green = QRadioButton("Yashil")
blue = QRadioButton("Ko'k")

red.toggled.connect(lambda: oyna.setStyleSheet("background-color: red;") if red.isChecked() else None)
green.toggled.connect(lambda: oyna.setStyleSheet("background-color: green;") if green.isChecked() else None)
blue.toggled.connect(lambda: oyna.setStyleSheet("background-color: blue;") if blue.isChecked() else None)

layout.addWidget(red)
layout.addWidget(green)
layout.addWidget(blue)

oyna.setLayout(layout)
oyna.show()

app.exec_()
