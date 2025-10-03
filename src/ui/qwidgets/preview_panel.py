from PyQt6 import QtWidgets, QtCore

class PreviewPanel(QtWidgets.QGroupBox):
    def __init__(self, title="Xem trước", parent=None):
        super().__init__(title, parent)
        self.setMinimumHeight(200)
        
        self.text = QtWidgets.QPlainTextEdit()
        self.text.setReadOnly(True)
        self.text.setPlaceholderText("Thông tin xem trước sẽ hiển thị ở đây...")
        
        # Clear button
        clear_btn = QtWidgets.QPushButton("Xóa")
        clear_btn.clicked.connect(self.clear)
        
        lay = QtWidgets.QVBoxLayout(self)
        lay.addWidget(self.text)
        
        btn_layout = QtWidgets.QHBoxLayout()
        btn_layout.addStretch()
        btn_layout.addWidget(clear_btn)
        lay.addLayout(btn_layout)

    def add(self, line: str):
        self.text.appendPlainText(line)

    def set(self, text: str):
        self.text.setPlainText(text)

    def clear(self):
        self.text.clear()