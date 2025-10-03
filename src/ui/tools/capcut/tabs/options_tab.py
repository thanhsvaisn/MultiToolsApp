from PyQt6 import QtWidgets, QtCore

class OptionsTab(QtWidgets.QWidget):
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

        # Cutting options
        cut_group = QtWidgets.QGroupBox("Tùy chọn Cắt video")
        cut_layout = QtWidgets.QVBoxLayout(cut_group)
        
        self.cb_align = QtWidgets.QCheckBox("Căn chỉnh video theo khoảng ngắt giọng nói")
        self.cb_align.setToolTip("Tự động cắt video theo khoảng lặng trong giọng nói dựa trên phụ đề")
        cut_layout.addWidget(self.cb_align)
        
        self.sp_sensitivity = QtWidgets.QDoubleSpinBox()
        self.sp_sensitivity.setRange(0.1, 2.0)
        self.sp_sensitivity.setValue(1.0)
        self.sp_sensitivity.setSingleStep(0.1)
        cut_layout.addWidget(QtWidgets.QLabel("Độ nhạy phát hiện khoảng lặng:"))
        cut_layout.addWidget(self.sp_sensitivity)
        
        form.addRow(cut_group)

        # Export options
        export_group = QtWidgets.QGroupBox("Tùy chọn Xuất file")
        export_layout = QtWidgets.QFormLayout(export_group)
        
        self.cmb_quality = QtWidgets.QComboBox()
        self.cmb_quality.addItems(["Rất cao", "Cao", "Trung bình", "Thấp"])
        export_layout.addRow("Chất lượng xuất:", self.cmb_quality)
        
        self.cmb_format = QtWidgets.QComboBox()
        self.cmb_format.addItems(["MP4", "MOV", "AVI", "WMV"])
        export_layout.addRow("Định dạng:", self.cmb_format)
        
        self.cb_backup = QtWidgets.QCheckBox("Tự động sao lưu trước khi xuất")
        self.cb_backup.setChecked(True)
        export_layout.addRow(self.cb_backup)
        
        form.addRow(export_group)

        # Advanced options
        advanced_group = QtWidgets.QGroupBox("Tùy chọn Nâng cao")
        advanced_layout = QtWidgets.QFormLayout(advanced_group)
        
        self.cb_optimize = QtWidgets.QCheckBox("Tối ưu hóa cho thiết bị di động")
        advanced_layout.addRow(self.cb_optimize)
        
        self.cb_metadata = QtWidgets.QCheckBox("Giữ siêu dữ liệu gốc")
        advanced_layout.addRow(self.cb_metadata)
        
        self.cb_parallel = QtWidgets.QCheckBox("Xử lý song song (nhiều CPU)")
        self.cb_parallel.setChecked(True)
        advanced_layout.addRow(self.cb_parallel)
        
        form.addRow(advanced_group)

        # Apply button
        btn_apply = QtWidgets.QPushButton("Áp dụng tùy chọn")
        btn_apply.setStyleSheet("QPushButton { background-color: #607D8B; color: white; padding: 10px; }")
        btn_apply.clicked.connect(self._apply)
        form.addRow(btn_apply)

    def _apply(self):
        self.state.cutting.align_to_voice_pauses = self.cb_align.isChecked()
        self.state.cutting.sensitivity = self.sp_sensitivity.value()
        
        self.state.export.quality = self.cmb_quality.currentText()
        self.state.export.format = self.cmb_format.currentText()
        self.state.export.backup = self.cb_backup.isChecked()
        
        self.state.advanced.optimize_mobile = self.cb_optimize.isChecked()
        self.state.advanced.keep_metadata = self.cb_metadata.isChecked()
        self.state.advanced.parallel_processing = self.cb_parallel.isChecked()
        
        self.on_state_changed()
        QtWidgets.QMessageBox.information(self, "Thành công", "Đã áp dụng tùy chọn")