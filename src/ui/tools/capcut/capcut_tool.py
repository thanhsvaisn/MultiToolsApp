from PyQt6 import QtWidgets, QtCore
from .base_tool import CapcutBaseTool
from .tabs.video_tab import VideoTab
from .tabs.voice_tab import VoiceTab
from .tabs.subtitle_tab import SubtitleTab
from .tabs.effects_tab import EffectsTab
from .tabs.options_tab import OptionsTab
from services.capcut_repo import CapcutRepo
from services.capcut_editor import CapcutEditor
from utils.path_utils import list_video_files
from utils.json_utils import dumps

class CapcutTool(CapcutBaseTool):
    def __init__(self, parent=None):
        super().__init__(parent)
        
        # Preview area
        self.preview = QtWidgets.QPlainTextEdit()
        self.preview.setReadOnly(True)
        self.preview.setPlaceholderText("Thông tin xem trước và kết quả sẽ hiển thị ở đây...")
        
        # Tabs
        self.video_tab = VideoTab(self.state, self._state_changed, self._add_preview)
        self.voice_tab = VoiceTab(self.state, self._state_changed)
        self.subtitle_tab = SubtitleTab(self.state, self._state_changed)
        self.effects_tab = EffectsTab(self.state, self._state_changed)
        self.options_tab = OptionsTab(self.state, self._state_changed)

        self.tabs.addTab(self.video_tab, "🎬 Video")
        self.tabs.addTab(self.voice_tab, "🎵 Voice")
        self.tabs.addTab(self.subtitle_tab, "📝 Subtitle")
        self.tabs.addTab(self.effects_tab, "✨ Hiệu ứng")
        self.tabs.addTab(self.options_tab, "⚙️ Tùy chọn")

        # Action buttons
        button_layout = QtWidgets.QHBoxLayout()
        
        btn_write = QtWidgets.QPushButton("💾 Ghi vào draft_content.json")
        btn_write.setStyleSheet("QPushButton { background-color: #4CAF50; color: white; padding: 12px; font-weight: bold; }")
        btn_write.clicked.connect(self.write_to_draft)
        
        btn_clear = QtWidgets.QPushButton("🗑️ Xóa preview")
        btn_clear.setStyleSheet("QPushButton { background-color: #f44336; color: white; padding: 12px; }")
        btn_clear.clicked.connect(self.preview.clear)
        
        button_layout.addWidget(btn_write)
        button_layout.addWidget(btn_clear)
        button_layout.addStretch()

        # Add preview and buttons to main layout
        main_layout = self.layout()
        main_layout.addWidget(self.preview)
        main_layout.addLayout(button_layout)

    def _add_preview(self, line: str):
        self.preview.appendPlainText(line)

    def _state_changed(self):
        # Update UI based on state changes
        pass

    def write_to_draft(self):
        if not self.state.draft_path:
            QtWidgets.QMessageBox.warning(self, "Thiếu draft", "Hãy chọn draft_content.json ở tab Video")
            return
            
        try:
            # Simulate processing (backend will be implemented later)
            self.preview.appendPlainText("\n=== BẮT ĐẦU XỬ LÝ ===")
            self.preview.appendPlainText(f"Đang xử lý: {self.state.draft_path}")
            
            # Simulate different processing steps
            if self.state.media_folder:
                self.preview.appendPlainText(f"📁 Đã thêm video từ: {self.state.media_folder}")
            
            if self.state.voice.src:
                self.preview.appendPlainText(f"🎵 Đã xử lý audio: {self.state.voice.src}")
            
            if self.state.effects.enabled:
                mode = "tự động" if self.state.effects.mode == "auto_all" else "thủ công"
                self.preview.appendPlainText(f"✨ Đã áp dụng hiệu ứng ({mode})")
            
            self.preview.appendPlainText("✅ Xử lý hoàn tất (chế độ UI demo)")
            self.preview.appendPlainText("⚠️ Lưu ý: Backend sẽ được triển khai sau")
            
            QtWidgets.QMessageBox.information(
                self, 
                "Thành công", 
                "Đã mô phỏng xử lý thành công!\nBackend sẽ được triển khai trong giai đoạn tiếp theo."
            )
            
        except Exception as e:
            QtWidgets.QMessageBox.critical(self, "Lỗi", f"Lỗi trong quá trình xử lý: {str(e)}")
            self.preview.appendPlainText(f"❌ Lỗi: {str(e)}")