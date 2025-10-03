from PyQt6.QtWidgets import QStatusBar, QLabel, QHBoxLayout, QWidget
from PyQt6.QtCore import QTimer, Qt

class StatusBar(QStatusBar):
    """Thanh trạng thái tùy chỉnh"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setup_ui()
    
    def setup_ui(self):
        """Thiết lập giao diện status bar"""
        self.setStyleSheet("""
            QStatusBar {
                background: #f1f5f9;
                color: #475569;
                border-top: 1px solid #cbd5e1;
                padding: 4px 8px;
            }
        """)
        
        # Status message label
        self.status_label = QLabel("Sẵn sàng")
        self.status_label.setAlignment(Qt.AlignmentFlag.AlignLeft)
        self.addWidget(self.status_label)
        
        # Version info
        version_label = QLabel("v1.0.0")
        version_label.setAlignment(Qt.AlignmentFlag.AlignRight)
        version_label.setStyleSheet("color: #64748b;")
        self.addPermanentWidget(version_label)
    
    def show_message(self, message, timeout=0):
        """Hiển thị thông báo tạm thời"""
        self.status_label.setText(message)
        
        if timeout > 0:
            QTimer.singleShot(timeout, self.clear_message)
    
    def clear_message(self):
        """Xóa thông báo"""
        self.status_label.setText("Sẵn sàng")