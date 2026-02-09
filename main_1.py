from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QPushButton

app = QApplication([])

oyna = QWidget()
oyna.setWindowTitle("Tugmalar")

layout = QVBoxLayout()

btn1 = QPushButton("Tugma 1")
btn2 = QPushButton("Tugma 2")
btn3 = QPushButton("Tugma 3")

btn1.clicked.connect(lambda: print("Tugma 1 bosildi"))
btn2.clicked.connect(lambda: print("Tugma 2 bosildi"))
btn3.clicked.connect(lambda: print("Tugma 3 bosildi"))

layout.addWidget(btn1)
layout.addWidget(btn2)
layout.addWidget(btn3)

oyna.setLayout(layout)
oyna.show()

app.exec_()
