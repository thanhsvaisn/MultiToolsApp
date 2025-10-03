from PyQt6 import QtWidgets, QtCore

class VoiceTab(QtWidgets.QWidget):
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

        # Source section
        source_group = QtWidgets.QGroupBox("Nguồn Âm thanh")
        source_layout = QtWidgets.QFormLayout(source_group)
        
        self.ed_src = QtWidgets.QLineEdit()
        self.ed_src.setPlaceholderText("Đường dẫn file audio hoặc URL")
        btn_src = QtWidgets.QPushButton("Chọn file...")
        btn_src.clicked.connect(self._choose_src)
        
        src_hbox = QtWidgets.QHBoxLayout()
        src_hbox.addWidget(self.ed_src, 1)
        src_hbox.addWidget(btn_src)
        source_layout.addRow("File audio:", src_hbox)
        form.addRow(source_group)

        # Audio processing section
        processing_group = QtWidgets.QGroupBox("Xử lý Âm thanh")
        processing_layout = QtWidgets.QFormLayout(processing_group)
        
        self.sp_gain = QtWidgets.QDoubleSpinBox()
        self.sp_gain.setRange(-24, 24)
        self.sp_gain.setValue(0.0)
        self.sp_gain.setSingleStep(0.5)
        processing_layout.addRow("Tăng giảm âm lượng (dB):", self.sp_gain)
        
        self.cb_norm = QtWidgets.QCheckBox("Chuẩn hóa âm lượng")
        processing_layout.addRow(self.cb_norm)
        
        self.cb_denoise = QtWidgets.QCheckBox("Giảm nhiễu")
        processing_layout.addRow(self.cb_denoise)
        
        self.cb_enhance = QtWidgets.QCheckBox("Cải thiện chất lượng giọng nói")
        processing_layout.addRow(self.cb_enhance)
        
        form.addRow(processing_group)

        # Vocal processing section
        vocal_group = QtWidgets.QGroupBox("Xử lý Giọng nói")
        vocal_layout = QtWidgets.QFormLayout(vocal_group)
        
        self.cb_split = QtWidgets.QCheckBox("Tách giọng nói khỏi nhạc nền")
        vocal_layout.addRow(self.cb_split)
        
        self.cb_keep = QtWidgets.QCheckBox("Giữ lại lời bài hát")
        self.cb_keep.setChecked(True)
        vocal_layout.addRow(self.cb_keep)
        
        self.sp_inten = QtWidgets.QDoubleSpinBox()
        self.sp_inten.setRange(0.0, 1.0)
        self.sp_inten.setSingleStep(0.1)
        self.sp_inten.setValue(0.5)
        vocal_layout.addRow("Cường độ xử lý:", self.sp_inten)
        
        form.addRow(vocal_group)

        # Advanced section
        advanced_group = QtWidgets.QGroupBox("Nâng cao")
        advanced_layout = QtWidgets.QFormLayout(advanced_group)
        
        self.ed_filters = QtWidgets.QLineEdit()
        self.ed_filters.setPlaceholderText("hp_80hz, compressor, equalizer")
        advanced_layout.addRow("Bộ lọc audio:", self.ed_filters)
        
        self.sp_speed = QtWidgets.QDoubleSpinBox()
        self.sp_speed.setRange(0.5, 2.0)
        self.sp_speed.setValue(1.0)
        self.sp_speed.setSingleStep(0.1)
        advanced_layout.addRow("Tốc độ phát:", self.sp_speed)
        
        form.addRow(advanced_group)

        # Apply button
        btn_apply = QtWidgets.QPushButton("Áp dụng cài đặt âm thanh")
        btn_apply.setStyleSheet("QPushButton { background-color: #2196F3; color: white; padding: 10px; }")
        btn_apply.clicked.connect(self._apply)
        form.addRow(btn_apply)

    def _choose_src(self):
        p, _ = QtWidgets.QFileDialog.getOpenFileName(
            self, "Chọn file audio", "", 
            "Audio Files (*.mp3 *.wav *.ogg *.m4a);;All Files (*)"
        )
        if p:
            self.ed_src.setText(p)

    def _apply(self):
        self.state.voice.src = self.ed_src.text().strip() or None
        self.state.voice.volume_gain_db = self.sp_gain.value()
        self.state.voice.normalize = self.cb_norm.isChecked()
        self.state.voice.denoise = self.cb_denoise.isChecked()
        self.state.voice.enhance = self.cb_enhance.isChecked()
        self.state.voice.split_vocals = self.cb_split.isChecked()
        self.state.voice.keep_vocals = self.cb_keep.isChecked()
        self.state.voice.intensity = self.sp_inten.value()
        self.state.voice.filters = [s.strip() for s in self.ed_filters.text().split(',') if s.strip()]
        self.state.voice.speed = self.sp_speed.value()
        
        self.on_state_changed()
        
        if self.state.voice.src:
            QtWidgets.QMessageBox.information(self, "Thành công", "Đã áp dụng cài đặt âm thanh")