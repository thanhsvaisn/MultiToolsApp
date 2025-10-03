from PyQt6 import QtWidgets, QtCore

class SubtitleTab(QtWidgets.QWidget):
    def __init__(self, state, on_state_changed, parent=None):
        super().__init__(parent)
        self.state = state
        self.on_state_changed = on_state_changed
        
        layout = QtWidgets.QVBoxLayout(self)
        layout.setAlignment(QtCore.Qt.AlignmentFlag.AlignTop)
        
        scroll = QtWidgets.QScrollArea()
        scroll.setWidgetResizable(True)
        content = QtWidgets.QWidget()
        form = QtWidgets.QFormLayout(content)
        scroll.setWidget(content)
        layout.addWidget(scroll)

        # Main settings
        main_group = QtWidgets.QGroupBox("Cài đặt Phụ đề")
        main_layout = QtWidgets.QFormLayout(main_group)
        
        self.cb_enabled = QtWidgets.QCheckBox("Bật phụ đề")
        self.cb_enabled.setChecked(True)
        main_layout.addRow(self.cb_enabled)
        
        self.cmb_template = QtWidgets.QComboBox()
        self.cmb_template.addItems(["Mặc định", "Karaoke", "Phim điện ảnh", "Hiện đại", "Cổ điển"])
        main_layout.addRow("Mẫu phụ đề:", self.cmb_template)
        
        self.sp_size = QtWidgets.QSpinBox()
        self.sp_size.setRange(10, 96)
        self.sp_size.setValue(36)
        main_layout.addRow("Cỡ chữ:", self.sp_size)
        
        self.cb_preview = QtWidgets.QCheckBox("Hiển thị xem trước")
        self.cb_preview.setChecked(True)
        main_layout.addRow(self.cb_preview)
        
        form.addRow(main_group)

        # Style settings
        style_group = QtWidgets.QGroupBox("Tùy chỉnh Kiểu dáng")
        style_layout = QtWidgets.QFormLayout(style_group)
        
        self.cmb_font = QtWidgets.QComboBox()
        self.cmb_font.addItems(["Arial", "Helvetica", "Times New Roman", "Roboto", "Open Sans"])
        style_layout.addRow("Font chữ:", self.cmb_font)
        
        self.btn_color = QtWidgets.QPushButton("Chọn màu chữ")
        self.btn_color.clicked.connect(self._choose_color)
        style_layout.addRow("Màu chữ:", self.btn_color)
        
        self.btn_bg = QtWidgets.QPushButton("Chọn màu nền")
        self.btn_bg.clicked.connect(self._choose_bg_color)
        style_layout.addRow("Màu nền:", self.btn_bg)
        
        form.addRow(style_group)

        # Position settings
        pos_group = QtWidgets.QGroupBox("Vị trí Phụ đề")
        pos_layout = QtWidgets.QFormLayout(pos_group)
        
        self.cmb_position = QtWidgets.QComboBox()
        self.cmb_position.addItems(["Dưới cùng", "Trên cùng", "Giữa", "Tùy chỉnh"])
        pos_layout.addRow("Vị trí:", self.cmb_position)
        
        self.sp_margin = QtWidgets.QSpinBox()
        self.sp_margin.setRange(0, 200)
        self.sp_margin.setValue(50)
        self.sp_margin.setSuffix(" px")
        pos_layout.addRow("Khoảng cách lề:", self.sp_margin)
        
        form.addRow(pos_group)

        # Apply button
        btn_apply = QtWidgets.QPushButton("Áp dụng cài đặt phụ đề")
        btn_apply.setStyleSheet("QPushButton { background-color: #FF9800; color: white; padding: 10px; }")
        btn_apply.clicked.connect(self._apply)
        form.addRow(btn_apply)

    def _choose_color(self):
        color = QtWidgets.QColorDialog.getColor()
        if color.isValid():
            self.btn_color.setStyleSheet(f"background-color: {color.name()};")

    def _choose_bg_color(self):
        color = QtWidgets.QColorDialog.getColor()
        if color.isValid():
            self.btn_bg.setStyleSheet(f"background-color: {color.name()};")

    def _apply(self):
        self.state.subtitle.enabled = self.cb_enabled.isChecked()
        self.state.subtitle.template = self.cmb_template.currentText()
        self.state.subtitle.font_size = self.sp_size.value()
        self.state.subtitle.preview = self.cb_preview.isChecked()
        
        self.on_state_changed()
        QtWidgets.QMessageBox.information(self, "Thành công", "Đã áp dụng cài đặt phụ đề")