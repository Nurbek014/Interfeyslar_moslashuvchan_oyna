from PyQt5.QtWidgets import QApplication, QWidget, QHBoxLayout, QVBoxLayout, QPushButton, QLabel
from PyQt5.QtCore import Qt

app = QApplication([])

oyna = QWidget()
oyna.setWindowTitle("Matn va harakat")

label = QLabel("O'rtaga")
label.setAlignment(Qt.AlignCenter)

btn_left = QPushButton("Chapga")
btn_center = QPushButton("O'rtaga")
btn_right = QPushButton("O'ngga")

btn_left.clicked.connect(lambda: (label.setText("Chapga"), label.setAlignment(Qt.AlignLeft)))
btn_center.clicked.connect(lambda: (label.setText("O'rtaga"), label.setAlignment(Qt.AlignCenter)))
btn_right.clicked.connect(lambda: (label.setText("O'ngga"), label.setAlignment(Qt.AlignRight)))

h_layout = QHBoxLayout()
h_layout.addWidget(btn_left)
h_layout.addWidget(btn_center)
h_layout.addWidget(btn_right)

v_layout = QVBoxLayout()
v_layout.addLayout(h_layout)
v_layout.addWidget(label)

oyna.setLayout(v_layout)
oyna.show()

app.exec_()
