from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QComboBox, QLabel

app = QApplication([])

oyna = QWidget()
oyna.setWindowTitle("QComboBox")

layout = QVBoxLayout()

combo = QComboBox()
combo.addItems(["Python", "C++", "Java"])

label = QLabel("")

combo.currentTextChanged.connect(lambda text: label.setText(text))

layout.addWidget(combo)
layout.addWidget(label)

oyna.setLayout(layout)
oyna.show()

app.exec_()
