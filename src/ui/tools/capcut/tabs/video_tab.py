from PyQt6 import QtWidgets, QtCore
from pathlib import Path

class VideoTab(QtWidgets.QWidget):
    def __init__(self, state, on_state_changed, on_add_preview, parent=None):
        super().__init__(parent)
        self.state = state
        self.on_state_changed = on_state_changed
        self.on_add_preview = on_add_preview
        
        # Main layout
        layout = QtWidgets.QVBoxLayout(self)
        layout.setAlignment(QtCore.Qt.AlignmentFlag.AlignTop)
        
        # Scroll area
        scroll = QtWidgets.QScrollArea()
        scroll.setWidgetResizable(True)
        scroll_content = QtWidgets.QWidget()
        form = QtWidgets.QFormLayout(scroll_content)
        form.setFieldGrowthPolicy(QtWidgets.QFormLayout.FieldGrowthPolicy.AllNonFixedFieldsGrow)
        scroll.setWidget(scroll_content)
        layout.addWidget(scroll)

        # Draft path section
        draft_group = QtWidgets.QGroupBox("Draft Content")
        draft_layout = QtWidgets.QFormLayout(draft_group)
        
        self.ed_draft = QtWidgets.QLineEdit()
        self.ed_draft.setPlaceholderText("Đường dẫn đến draft_content.json")
        btn_browse_draft = QtWidgets.QPushButton("Chọn file...")
        btn_browse_draft.clicked.connect(self._choose_draft)
        
        draft_hbox = QtWidgets.QHBoxLayout()
        draft_hbox.addWidget(self.ed_draft, 1)
        draft_hbox.addWidget(btn_browse_draft)
        draft_layout.addRow("File draft:", draft_hbox)
        
        form.addRow(draft_group)

        # Video sources section
        source_group = QtWidgets.QGroupBox("Nguồn Video")
        source_layout = QtWidgets.QFormLayout(source_group)
        
        # Video link
        self.ed_link = QtWidgets.QLineEdit()
        self.ed_link.setPlaceholderText("https://example.com/video.mp4")
        btn_add_link = QtWidgets.QPushButton("Thêm link")
        btn_add_link.clicked.connect(self._add_link)
        
        link_hbox = QtWidgets.QHBoxLayout()
        link_hbox.addWidget(self.ed_link, 1)
        link_hbox.addWidget(btn_add_link)
        source_layout.addRow("Video link:", link_hbox)
        
        # Video folder
        self.ed_folder = QtWidgets.QLineEdit()
        self.ed_folder.setPlaceholderText("Đường dẫn đến thư mục video")
        btn_browse_folder = QtWidgets.QPushButton("Chọn folder...")
        btn_browse_folder.clicked.connect(self._choose_folder)
        btn_add_folder = QtWidgets.QPushButton("Thêm video")
        btn_add_folder.clicked.connect(self._add_folder)
        
        folder_hbox = QtWidgets.QHBoxLayout()
        folder_hbox.addWidget(self.ed_folder, 1)
        folder_hbox.addWidget(btn_browse_folder)
        folder_hbox.addWidget(btn_add_folder)
        source_layout.addRow("Thư mục video:", folder_hbox)
        
        form.addRow(source_group)

        # Video effects section
        effects_group = QtWidgets.QGroupBox("Hiệu Ứng Video")
        effects_layout = QtWidgets.QFormLayout(effects_group)
        
        # Zoom
        self.sp_zoom = QtWidgets.QDoubleSpinBox()
        self.sp_zoom.setRange(0.1, 5.0)
        self.sp_zoom.setSingleStep(0.1)
        self.sp_zoom.setValue(1.0)
        effects_layout.addRow("Tỉ lệ zoom:", self.sp_zoom)
        
        # Speed
        speed_group = QtWidgets.QGroupBox("Tốc độ")
        speed_layout = QtWidgets.QVBoxLayout(speed_group)
        
        self.rb_fixed = QtWidgets.QRadioButton("Cố định")
        self.rb_range = QtWidgets.QRadioButton("Khoảng ngẫu nhiên")
        self.rb_fixed.setChecked(True)
        
        fixed_layout = QtWidgets.QHBoxLayout()
        fixed_layout.addWidget(self.rb_fixed)
        self.sp_fixed = QtWidgets.QDoubleSpinBox()
        self.sp_fixed.setRange(0.1, 4.0)
        self.sp_fixed.setValue(1.0)
        self.sp_fixed.setSingleStep(0.1)
        fixed_layout.addWidget(self.sp_fixed)
        fixed_layout.addStretch()
        
        range_layout = QtWidgets.QHBoxLayout()
        range_layout.addWidget(self.rb_range)
        self.sp_lo = QtWidgets.QDoubleSpinBox()
        self.sp_lo.setRange(0.1, 4.0)
        self.sp_lo.setValue(0.8)
        self.sp_lo.setSingleStep(0.1)
        self.sp_hi = QtWidgets.QDoubleSpinBox()
        self.sp_hi.setRange(0.1, 4.0)
        self.sp_hi.setValue(1.2)
        self.sp_hi.setSingleStep(0.1)
        range_layout.addWidget(self.sp_lo)
        range_layout.addWidget(QtWidgets.QLabel("đến"))
        range_layout.addWidget(self.sp_hi)
        range_layout.addStretch()
        
        speed_layout.addLayout(fixed_layout)
        speed_layout.addLayout(range_layout)
        effects_layout.addRow(speed_group)
        
        # Smoothing
        smooth_group = QtWidgets.QGroupBox("Làm mượt chuyển động")
        smooth_layout = QtWidgets.QVBoxLayout(smooth_group)
        
        self.cb_smooth = QtWidgets.QCheckBox("Bật làm mượt")
        self.cmb_method = QtWidgets.QComboBox()
        self.cmb_method.addItems(["Frame Blend", "Optical Flow"])
        self.cmb_method.setEnabled(False)
        
        self.cb_smooth.toggled.connect(self.cmb_method.setEnabled)
        
        smooth_layout.addWidget(self.cb_smooth)
        smooth_layout.addWidget(QtWidgets.QLabel("Phương pháp:"))
        smooth_layout.addWidget(self.cmb_method)
        effects_layout.addRow(smooth_group)
        
        form.addRow(effects_group)

        # Apply button
        btn_apply = QtWidgets.QPushButton("Áp dụng thay đổi")
        btn_apply.setStyleSheet("QPushButton { background-color: #4CAF50; color: white; padding: 10px; }")
        btn_apply.clicked.connect(self._apply)
        form.addRow(btn_apply)

    def _choose_draft(self):
        p, _ = QtWidgets.QFileDialog.getOpenFileName(
            self, "Chọn draft_content.json", "", "JSON Files (*.json)"
        )
        if p:
            self.ed_draft.setText(p)
            self.state.draft_path = Path(p)
            self.on_state_changed()
            self.on_add_preview(f"Đã chọn draft: {p}")

    def _add_link(self):
        url = self.ed_link.text().strip()
        if url:
            if url.startswith(('http://', 'https://')):
                self.on_add_preview(f"+ Thêm video link: {url}")
                self.ed_link.clear()
            else:
                QtWidgets.QMessageBox.warning(self, "Cảnh báo", "URL phải bắt đầu với http:// hoặc https://")

    def _choose_folder(self):
        d = QtWidgets.QFileDialog.getExistingDirectory(self, "Chọn thư mục video")
        if d:
            self.ed_folder.setText(d)
            self.state.media_folder = Path(d)

    def _add_folder(self):
        if self.state.media_folder and self.state.media_folder.exists():
            self.on_add_preview(f"+ Thêm video từ folder: {self.state.media_folder}")
        else:
            QtWidgets.QMessageBox.warning(self, "Cảnh báo", "Vui lòng chọn thư mục hợp lệ")

    def _apply(self):
        if not self.ed_draft.text().strip():
            QtWidgets.QMessageBox.warning(self, "Cảnh báo", "Vui lòng chọn file draft_content.json")
            return
            
        # Persist state values from UI
        self.state.zoom_scale = self.sp_zoom.value()
        if self.rb_fixed.isChecked():
            self.state.speed.fixed = self.sp_fixed.value()
            self.state.speed.range = None
        else:
            self.state.speed.fixed = None
            self.state.speed.range = (self.sp_lo.value(), self.sp_hi.value())
            
        self.state.smoothing.enabled = self.cb_smooth.isChecked()
        self.state.smoothing.method = self.cmb_method.currentText().lower().replace(" ", "_") if self.cb_smooth.isChecked() else None
        
        self.on_state_changed()
        self.on_add_preview("✅ Đã áp dụng cài đặt video")