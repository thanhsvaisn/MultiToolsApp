"""
CapCut Integration Page - Trang tích hợp CapCut
"""

from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                            QPushButton, QFrame, QTextEdit, QProgressBar)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont

class CapcutIntegrationPage(QWidget):
    """Trang tích hợp CapCut - Trang mặc định"""
    
    def __init__(self):
        super().__init__()
        self.setup_ui()
    
    def setup_ui(self):
        """Thiết lập giao diện trang CapCut"""
        layout = QVBoxLayout(self)
        layout.setContentsMargins(30, 20, 30, 20)
        layout.setSpacing(20)
        
        # Header
        header_label = QLabel("🎬 Tích Hợp CapCut")
        header_label.setStyleSheet("""
            QLabel {
                font-size: 28px;
                font-weight: bold;
                color: #1e293b;
                margin-bottom: 10px;
            }
        """)
        layout.addWidget(header_label)
        
        # Welcome message
        welcome_label = QLabel("Chào mừng đến với MultiTools App!")
        welcome_label.setStyleSheet("""
            QLabel {
                font-size: 18px;
                color: #64748b;
                margin-bottom: 10px;
            }
        """)
        layout.addWidget(welcome_label)
        
        # Description
        desc_label = QLabel(
            "Tích hợp với CapCut Desktop để quản lý project và export video tự động. "
            "Đây là trang mặc định của ứng dụng."
        )
        desc_label.setStyleSheet("""
            QLabel {
                font-size: 16px;
                color: #64748b;
                margin-bottom: 30px;
            }
        """)
        desc_label.setWordWrap(True)
        layout.addWidget(desc_label)
        
        # Main content
        self.setup_main_content(layout)
    
    def setup_main_content(self, layout):
        """Thiết lập nội dung chính"""
        # Content container
        content_widget = QWidget()
        content_layout = QHBoxLayout(content_widget)
        content_layout.setSpacing(30)
        
        # Left panel - Controls
        left_panel = self.setup_controls_panel()
        content_layout.addWidget(left_panel, 1)
        
        # Right panel - Status
        right_panel = self.setup_status_panel()
        content_layout.addWidget(right_panel, 1)
        
        layout.addWidget(content_widget)
    
    def setup_controls_panel(self):
        """Thiết lập panel điều khiển"""
        panel = QFrame()
        panel.setStyleSheet("""
            QFrame {
                background: #f8fafc;
                border: 2px solid #e2e8f0;
                border-radius: 12px;
                padding: 25px;
            }
        """)
        
        panel_layout = QVBoxLayout(panel)
        panel_layout.setSpacing(20)
        
        # Section title
        title_label = QLabel("Điều Khiển")
        title_label.setStyleSheet("""
            QLabel {
                font-size: 20px;
                font-weight: bold;
                color: #334155;
                margin-bottom: 10px;
            }
        """)
        panel_layout.addWidget(title_label)
        
        # Connect button
        connect_btn = QPushButton("🔗 Kết Nối CapCut")
        connect_btn.setStyleSheet("""
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #4f46e5, stop:1 #3730a3);
                color: white;
                border: none;
                border-radius: 8px;
                padding: 12px 20px;
                font-size: 14px;
                font-weight: bold;
            }
            QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #6366f1, stop:1 #4338ca);
            }
            QPushButton:pressed {
                background: #3730a3;
            }
        """)
        connect_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        panel_layout.addWidget(connect_btn)
        
        # Import project button
        import_btn = QPushButton("📂 Import Project")
        import_btn.setStyleSheet("""
            QPushButton {
                background: #f1f5f9;
                color: #475569;
                border: 2px solid #cbd5e1;
                border-radius: 8px;
                padding: 12px 20px;
                font-size: 14px;
                font-weight: bold;
            }
            QPushButton:hover {
                background: #e2e8f0;
                border: 2px solid #94a3b8;
            }
        """)
        import_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        panel_layout.addWidget(import_btn)
        
        # Export settings
        export_section = QLabel("Cài Đặt Export")
        export_section.setStyleSheet("""
            QLabel {
                font-size: 16px;
                font-weight: bold;
                color: #334155;
                margin-top: 20px;
                margin-bottom: 10px;
            }
        """)
        panel_layout.addWidget(export_section)
        
        # Resolution combo (placeholder)
        resolution_label = QLabel("Độ phân giải: 1080p")
        resolution_label.setStyleSheet("color: #64748b;")
        panel_layout.addWidget(resolution_label)
        
        # Format combo (placeholder)  
        format_label = QLabel("Định dạng: MP4")
        format_label.setStyleSheet("color: #64748b;")
        panel_layout.addWidget(format_label)
        
        panel_layout.addStretch()
        
        return panel
    
    def setup_status_panel(self):
        """Thiết lập panel trạng thái"""
        panel = QFrame()
        panel.setStyleSheet("""
            QFrame {
                background: #f0fdf4;
                border: 2px solid #bbf7d0;
                border-radius: 12px;
                padding: 25px;
            }
        """)
        
        panel_layout = QVBoxLayout(panel)
        panel_layout.setSpacing(20)
        
        # Section title
        title_label = QLabel("Trạng Thái")
        title_label.setStyleSheet("""
            QLabel {
                font-size: 20px;
                font-weight: bold;
                color: #166534;
                margin-bottom: 10px;
            }
        """)
        panel_layout.addWidget(title_label)
        
        # Connection status
        status_label = QLabel("🔴 Chưa kết nối")
        status_label.setStyleSheet("""
            QLabel {
                font-size: 16px;
                color: #dc2626;
                margin-bottom: 15px;
            }
        """)
        panel_layout.addWidget(status_label)
        
        # Info text
        info_text = QTextEdit()
        info_text.setPlainText(
            "Hướng dẫn sử dụng:\n\n"
            "1. Khởi động CapCut Desktop\n"
            "2. Nhấn 'Kết Nối CapCut'\n" 
            "3. Chọn project để làm việc\n"
            "4. Sử dụng các tính năng tích hợp\n\n"
            "Tính năng hỗ trợ:\n"
            "• Import project tự động\n"
            "• Export video hàng loạt\n"
            "• Quản lý template\n"
            "• Auto-save và backup"
        )
        info_text.setStyleSheet("""
            QTextEdit {
                background: white;
                border: 1px solid #bbf7d0;
                border-radius: 8px;
                padding: 15px;
                font-size: 14px;
                color: #374151;
                line-height: 1.5;
            }
        """)
        info_text.setReadOnly(True)
        panel_layout.addWidget(info_text)
        
        return panel