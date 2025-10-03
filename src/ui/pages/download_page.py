"""
Download Page - Trang download video
"""

from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                            QPushButton, QLineEdit, QTextEdit, QProgressBar,
                            QFrame, QComboBox)
from PyQt6.QtCore import Qt

class DownloadPage(QWidget):
    """Trang download video"""
    
    def __init__(self):
        super().__init__()
        self.setup_ui()
    
    def setup_ui(self):
        """Thiết lập giao diện trang download"""
        layout = QVBoxLayout(self)
        layout.setContentsMargins(30, 20, 30, 20)
        layout.setSpacing(20)
        
        # Header
        header_label = QLabel("📥 Download Video")
        header_label.setStyleSheet("""
            QLabel {
                font-size: 28px;
                font-weight: bold;
                color: #1e293b;
                margin-bottom: 10px;
            }
        """)
        layout.addWidget(header_label)
        
        # Description
        desc_label = QLabel("Tải video từ YouTube, TikTok, Facebook và nhiều nền tảng khác")
        desc_label.setStyleSheet("""
            QLabel {
                font-size: 16px;
                color: #64748b;
                margin-bottom: 30px;
            }
        """)
        layout.addWidget(desc_label)
        
        # URL input section
        self.setup_url_section(layout)
        
        # Progress section
        self.setup_progress_section(layout)
        
        # History section
        self.setup_history_section(layout)
    
    def setup_url_section(self, layout):
        """Thiết lập phần nhập URL"""
        url_frame = QFrame()
        url_frame.setStyleSheet("""
            QFrame {
                background: #f8fafc;
                border: 2px solid #e2e8f0;
                border-radius: 12px;
                padding: 25px;
            }
        """)
        
        url_layout = QVBoxLayout(url_frame)
        url_layout.setSpacing(15)
        
        # Title
        title_label = QLabel("Nhập URL Video")
        title_label.setStyleSheet("""
            QLabel {
                font-size: 18px;
                font-weight: bold;
                color: #334155;
            }
        """)
        url_layout.addWidget(title_label)
        
        # URL input and platform selection
        input_layout = QHBoxLayout()
        
        # Platform combo
        self.platform_combo = QComboBox()
        self.platform_combo.addItems(["Tự động", "YouTube", "TikTok", "Facebook", "Instagram"])
        self.platform_combo.setStyleSheet("""
            QComboBox {
                background: white;
                border: 2px solid #cbd5e1;
                border-radius: 6px;
                padding: 8px 12px;
                min-width: 120px;
            }
        """)
        input_layout.addWidget(self.platform_combo)
        
        # URL input
        self.url_input = QLineEdit()
        self.url_input.setPlaceholderText("https://www.youtube.com/watch?v=...")
        self.url_input.setStyleSheet("""
            QLineEdit {
                background: white;
                border: 2px solid #cbd5e1;
                border-radius: 6px;
                padding: 8px 12px;
                font-size: 14px;
            }
            QLineEdit:focus {
                border: 2px solid #3b82f6;
            }
        """)
        input_layout.addWidget(self.url_input, 1)
        
        url_layout.addLayout(input_layout)
        
        # Download button
        self.download_btn = QPushButton("🚀 Bắt Đầu Download")
        self.download_btn.setStyleSheet("""
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #059669, stop:1 #047857);
                color: white;
                border: none;
                border-radius: 8px;
                padding: 12px 24px;
                font-size: 14px;
                font-weight: bold;
            }
            QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #10b981, stop:1 #059669);
            }
            QPushButton:disabled {
                background: #9ca3af;
                color: #6b7280;
            }
        """)
        self.download_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        url_layout.addWidget(self.download_btn)
        
        layout.addWidget(url_frame)
    
    def setup_progress_section(self, layout):
        """Thiết lập phần tiến trình"""
        progress_frame = QFrame()
        progress_frame.setStyleSheet("""
            QFrame {
                background: #fffbeb;
                border: 2px solid #fcd34d;
                border-radius: 12px;
                padding: 20px;
            }
        """)
        
        progress_layout = QVBoxLayout(progress_frame)
        progress_layout.setSpacing(12)
        
        # Title
        title_label = QLabel("Tiến Trình Download")
        title_label.setStyleSheet("""
            QLabel {
                font-size: 16px;
                font-weight: bold;
                color: #92400e;
            }
        """)
        progress_layout.addWidget(title_label)
        
        # Progress bar
        self.progress_bar = QProgressBar()
        self.progress_bar.setStyleSheet("""
            QProgressBar {
                border: 1px solid #fbbf24;
                border-radius: 6px;
                background: #fef3c7;
                text-align: center;
                color: #92400e;
            }
            QProgressBar::chunk {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #f59e0b, stop:1 #d97706);
                border-radius: 5px;
            }
        """)
        self.progress_bar.setVisible(False)
        progress_layout.addWidget(self.progress_bar)
        
        # Status label
        self.status_label = QLabel("Sẵn sàng download...")
        self.status_label.setStyleSheet("color: #92400e;")
        progress_layout.addWidget(self.status_label)
        
        layout.addWidget(progress_frame)
    
    def setup_history_section(self, layout):
        """Thiết lập phần lịch sử"""
        history_frame = QFrame()
        history_frame.setStyleSheet("""
            QFrame {
                background: #f8fafc;
                border: 2px solid #e2e8f0;
                border-radius: 12px;
                padding: 20px;
            }
        """)
        
        history_layout = QVBoxLayout(history_frame)
        
        # Title
        title_label = QLabel("Lịch Sử Download")
        title_label.setStyleSheet("""
            QLabel {
                font-size: 18px;
                font-weight: bold;
                color: #334155;
                margin-bottom: 10px;
            }
        """)
        history_layout.addWidget(title_label)
        
        # History text
        history_text = QTextEdit()
        history_text.setPlainText(
            "Chưa có video nào được download...\n\n"
            "Video đã download sẽ xuất hiện ở đây."
        )
        history_text.setStyleSheet("""
            QTextEdit {
                background: white;
                border: 1px solid #cbd5e1;
                border-radius: 8px;
                padding: 15px;
                font-size: 14px;
                color: #64748b;
            }
        """)
        history_text.setReadOnly(True)
        history_layout.addWidget(history_text)
        
        layout.addWidget(history_frame)