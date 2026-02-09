from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QCheckBox, QLabel

app = QApplication([])

oyna = QWidget()
oyna.setWindowTitle("mahsulot")

layout = QVBoxLayout()

label = QLabel("Umumiy narx: 0 so'm")

olma = QCheckBox("Olma – 5000 so'm")
banan = QCheckBox("Banan – 7000 so'm")
uzum = QCheckBox("Uzum – 8000 so'm")

def hisobla():
    jami = 0
    if olma.isChecked():
        jami += 5000
    if banan.isChecked():
        jami += 7000
    if uzum.isChecked():
        jami += 8000
    label.setText(f"Umumiy narx: {jami} so'm")

olma.stateChanged.connect(hisobla)
banan.stateChanged.connect(hisobla)
uzum.stateChanged.connect(hisobla)

layout.addWidget(olma)
layout.addWidget(banan)
layout.addWidget(uzum)
layout.addWidget(label)

oyna.setLayout(layout)
oyna.show()

app.exec_()
