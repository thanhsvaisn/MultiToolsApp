from PyQt6 import QtWidgets, QtCore
from services.effects_catalog import EFFECTS

class EffectsTab(QtWidgets.QWidget):
    def __init__(self, state, on_state_changed, parent=None):
        super().__init__(parent)
        self.state = state
        self.on_state_changed = on_state_changed
        
        layout = QtWidgets.QVBoxLayout(self)
        layout.setAlignment(QtCore.Qt.AlignmentFlag.AlignTop)
        
        scroll = QtWidgets.QScrollArea()
        scroll.setWidgetResizable(True)
        content = QtWidgets.QWidget()
        content_layout = QtWidgets.QVBoxLayout(content)
        scroll.setWidget(content)
        layout.addWidget(scroll)

        # Enable effects
        enable_group = QtWidgets.QGroupBox("Bật Hiệu ứng")
        enable_layout = QtWidgets.QVBoxLayout(enable_group)
        
        self.cb_enable = QtWidgets.QCheckBox("Kích hoạt hiệu ứng")
        self.cb_enable.setChecked(False)
        enable_layout.addWidget(self.cb_enable)
        content_layout.addWidget(enable_group)

        # Mode selection
        mode_group = QtWidgets.QGroupBox("Chế độ Hiệu ứng")
        mode_layout = QtWidgets.QVBoxLayout(mode_group)
        
        self.rb_auto = QtWidgets.QRadioButton("Tự động áp dụng tất cả hiệu ứng")
        self.rb_sel = QtWidgets.QRadioButton("Chọn hiệu ứng thủ công")
        self.rb_auto.setChecked(True)
        
        mode_layout.addWidget(self.rb_auto)
        mode_layout.addWidget(self.rb_sel)
        content_layout.addWidget(mode_group)

        # Effects list
        list_group = QtWidgets.QGroupBox("Danh sách Hiệu ứng")
        list_layout = QtWidgets.QVBoxLayout(list_group)
        
        self.list = QtWidgets.QListWidget()
        self.list.setSelectionMode(QtWidgets.QAbstractItemView.SelectionMode.MultiSelection)
        
        for name, eid in EFFECTS.items():
            item = QtWidgets.QListWidgetItem(f"🎬 {name} ({eid})")
            item.setData(QtCore.Qt.ItemDataRole.UserRole, eid)
            self.list.addItem(item)
        
        list_layout.addWidget(self.list)
        content_layout.addWidget(list_group)

        # Intensity control
        intensity_group = QtWidgets.QGroupBox("Cường độ Hiệu ứng")
        intensity_layout = QtWidgets.QVBoxLayout(intensity_group)
        
        self.slider_intensity = QtWidgets.QSlider(QtCore.Qt.Orientation.Horizontal)
        self.slider_intensity.setRange(0, 100)
        self.slider_intensity.setValue(50)
        
        intensity_layout.addWidget(QtWidgets.QLabel("Cường độ hiệu ứng:"))
        intensity_layout.addWidget(self.slider_intensity)
        content_layout.addWidget(intensity_group)

        # Apply button
        btn_apply = QtWidgets.QPushButton("Áp dụng hiệu ứng")
        btn_apply.setStyleSheet("QPushButton { background-color: #9C27B0; color: white; padding: 10px; }")
        btn_apply.clicked.connect(self._apply)
        content_layout.addWidget(btn_apply)

    def _apply(self):
        self.state.effects.enabled = self.cb_enable.isChecked()
        self.state.effects.mode = "auto_all" if self.rb_auto.isChecked() else "selected"
        
        if self.state.effects.mode == "selected":
            sel = []
            for i in range(self.list.count()):
                it = self.list.item(i)
                if it.isSelected():
                    sel.append(it.data(QtCore.Qt.ItemDataRole.UserRole))
            self.state.effects.selected_ids = sel
        
        self.state.effects.intensity = self.slider_intensity.value() / 100.0
        
        self.on_state_changed()
        
        if self.state.effects.enabled:
            count = len(self.state.effects.selected_ids) if self.state.effects.mode == "selected" else "tất cả"
            QtWidgets.QMessageBox.information(
                self, 
                "Thành công", 
                f"Đã áp dụng {count} hiệu ứng với cường độ {self.state.effects.intensity * 100}%"
            )