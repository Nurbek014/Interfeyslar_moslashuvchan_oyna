from PyQt5.QtWidgets import QApplication, QWidget, QHBoxLayout, QVBoxLayout, QLineEdit, QPushButton, QComboBox

app = QApplication([])

oyna = QWidget()
oyna.setWindowTitle("QComboBox ga qo'shish")

line = QLineEdit()
btn = QPushButton("Qo'shish")
combo = QComboBox()

btn.clicked.connect(lambda: combo.addItem(line.text()))

h_layout = QHBoxLayout()
h_layout.addWidget(line)
h_layout.addWidget(btn)

v_layout = QVBoxLayout()
v_layout.addLayout(h_layout)
v_layout.addWidget(combo)

oyna.setLayout(v_layout)
oyna.show()

app.exec_()
