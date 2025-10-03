"""
Video Converter Page - Trang chuyển đổi video
"""

from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                            QPushButton, QFrame, QComboBox, QProgressBar,
                            QListWidget, QListWidgetItem, QCheckBox)
from PyQt6.QtCore import Qt

class VideoConverterPage(QWidget):
    """Trang chuyển đổi video"""
    
    def __init__(self):
        super().__init__()
        self.setup_ui()
    
    def setup_ui(self):
        """Thiết lập giao diện trang converter"""
        layout = QVBoxLayout(self)
        layout.setContentsMargins(30, 20, 30, 20)
        layout.setSpacing(20)
        
        # Header
        header_label = QLabel("🔄 Video Converter")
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
        desc_label = QLabel("Chuyển đổi video giữa các định dạng với chất lượng cao")
        desc_label.setStyleSheet("""
            QLabel {
                font-size: 16px;
                color: #64748b;
                margin-bottom: 30px;
            }
        """)
        layout.addWidget(desc_label)
        
        # Main converter area
        self.setup_converter_area(layout)
    
    def setup_converter_area(self, layout):
        """Thiết lập vùng converter chính"""
        # Main container
        main_container = QHBoxLayout()
        main_container.setSpacing(20)
        
        # Left panel - File list and settings
        left_panel = self.setup_files_panel()
        main_container.addWidget(left_panel, 1)
        
        # Right panel - Conversion settings
        right_panel = self.setup_settings_panel()
        main_container.addWidget(right_panel, 1)
        
        layout.addLayout(main_container)
    
    def setup_files_panel(self):
        """Thiết lập panel danh sách file"""
        panel = QFrame()
        panel.setStyleSheet("""
            QFrame {
                background: #f8fafc;
                border: 2px solid #e2e8f0;
                border-radius: 12px;
                padding: 20px;
            }
        """)
        
        panel_layout = QVBoxLayout(panel)
        panel_layout.setSpacing(15)
        
        # Title
        title_label = QLabel("Danh Sách Video")
        title_label.setStyleSheet("""
            QLabel {
                font-size: 18px;
                font-weight: bold;
                color: #334155;
            }
        """)
        panel_layout.addWidget(title_label)
        
        # Add files button
        add_files_btn = QPushButton("➕ Thêm Video")
        add_files_btn.setStyleSheet("""
            QPushButton {
                background: #3b82f6;
                color: white;
                border: none;
                border-radius: 6px;
                padding: 10px 16px;
                font-weight: bold;
            }
            QPushButton:hover {
                background: #2563eb;
            }
        """)
        add_files_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        panel_layout.addWidget(add_files_btn)
        
        # File list
        self.file_list = QListWidget()
        self.file_list.setStyleSheet("""
            QListWidget {
                background: white;
                border: 1px solid #cbd5e1;
                border-radius: 6px;
                padding: 5px;
            }
            QListWidget::item {
                padding: 8px;
                border-bottom: 1px solid #e2e8f0;
            }
            QListWidget::item:selected {
                background: #dbeafe;
                color: #1e40af;
            }
        """)
        
        # Add sample items
        sample_files = [
            "video1.mp4 (1920x1080)",
            "video2.mov (1280x720)", 
            "video3.avi (1920x1080)",
            "video4.mkv (3840x2160)"
        ]
        
        for file in sample_files:
            item = QListWidgetItem(file)
            self.file_list.addItem(item)
        
        panel_layout.addWidget(self.file_list)
        
        # Clear button
        clear_btn = QPushButton("🗑️ Xóa Tất Cả")
        clear_btn.setStyleSheet("""
            QPushButton {
                background: #ef4444;
                color: white;
                border: none;
                border-radius: 6px;
                padding: 8px 16px;
                font-weight: bold;
            }
            QPushButton:hover {
                background: #dc2626;
            }
        """)
        clear_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        panel_layout.addWidget(clear_btn)
        
        return panel
    
    def setup_settings_panel(self):
        """Thiết lập panel cài đặt chuyển đổi"""
        panel = QFrame()
        panel.setStyleSheet("""
            QFrame {
                background: #f8fafc;
                border: 2px solid #e2e8f0;
                border-radius: 12px;
                padding: 20px;
            }
        """)
        
        panel_layout = QVBoxLayout(panel)
        panel_layout.setSpacing(20)
        
        # Title
        title_label = QLabel("Cài Đặt Chuyển Đổi")
        title_label.setStyleSheet("""
            QLabel {
                font-size: 18px;
                font-weight: bold;
                color: #334155;
            }
        """)
        panel_layout.addWidget(title_label)
        
        # Format settings
        format_layout = QHBoxLayout()
        format_label = QLabel("Định dạng đầu ra:")
        format_label.setStyleSheet("color: #64748b;")
        format_layout.addWidget(format_label)
        
        self.format_combo = QComboBox()
        self.format_combo.addItems(["MP4", "AVI", "MOV", "MKV", "WEBM", "GIF"])
        self.format_combo.setStyleSheet("""
            QComboBox {
                background: white;
                border: 2px solid #cbd5e1;
                border-radius: 6px;
                padding: 6px 12px;
                min-width: 100px;
            }
        """)
        format_layout.addWidget(self.format_combo)
        format_layout.addStretch()
        panel_layout.addLayout(format_layout)
        
        # Quality settings
        quality_layout = QHBoxLayout()
        quality_label = QLabel("Chất lượng:")
        quality_label.setStyleSheet("color: #64748b;")
        quality_layout.addWidget(quality_label)
        
        self.quality_combo = QComboBox()
        self.quality_combo.addItems(["Rất cao", "Cao", "Trung bình", "Thấp"])
        self.quality_combo.setStyleSheet(self.format_combo.styleSheet())
        quality_layout.addWidget(self.quality_combo)
        quality_layout.addStretch()
        panel_layout.addLayout(quality_layout)
        
        # Resolution settings
        resolution_layout = QHBoxLayout()
        resolution_label = QLabel("Độ phân giải:")
        resolution_label.setStyleSheet("color: #64748b;")
        resolution_layout.addWidget(resolution_label)
        
        self.resolution_combo = QComboBox()
        self.resolution_combo.addItems(["Giữ nguyên", "4K", "1080p", "720p", "480p"])
        self.resolution_combo.setStyleSheet(self.format_combo.styleSheet())
        resolution_layout.addWidget(self.resolution_combo)
        resolution_layout.addStretch()
        panel_layout.addLayout(resolution_layout)
        
        # Options
        options_label = QLabel("Tùy chọn:")
        options_label.setStyleSheet("""
            QLabel {
                color: #64748b;
                font-weight: bold;
                margin-top: 10px;
            }
        """)
        panel_layout.addWidget(options_label)
        
        # Checkboxes
        self.keep_audio = QCheckBox("Giữ nguyên âm thanh")
        self.keep_audio.setChecked(True)
        self.keep_audio.setStyleSheet("color: #64748b;")
        panel_layout.addWidget(self.keep_audio)
        
        self.optimize_size = QCheckBox("Tối ưu kích thước file")
        self.optimize_size.setChecked(True)
        self.optimize_size.setStyleSheet("color: #64748b;")
        panel_layout.addWidget(self.optimize_size)
        
        self.preserve_metadata = QCheckBox("Giữ metadata")
        self.preserve_metadata.setChecked(False)
        self.preserve_metadata.setStyleSheet("color: #64748b;")
        panel_layout.addWidget(self.preserve_metadata)
        
        # Progress section
        progress_section = QLabel("Tiến Trình")
        progress_section.setStyleSheet("""
            QLabel {
                font-size: 16px;
                font-weight: bold;
                color: #334155;
                margin-top: 20px;
            }
        """)
        panel_layout.addWidget(progress_section)
        
        self.progress_bar = QProgressBar()
        self.progress_bar.setStyleSheet("""
            QProgressBar {
                border: 1px solid #cbd5e1;
                border-radius: 6px;
                background: #f1f5f9;
                text-align: center;
                color: #475569;
            }
            QProgressBar::chunk {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #ea580c, stop:1 #dc2626);
                border-radius: 5px;
            }
        """)
        panel_layout.addWidget(self.progress_bar)
        
        # Status label
        self.status_label = QLabel("Sẵn sàng chuyển đổi...")
        self.status_label.setStyleSheet("color: #64748b;")
        panel_layout.addWidget(self.status_label)
        
        # Convert button
        convert_btn = QPushButton("🔄 Bắt Đầu Chuyển Đổi")
        convert_btn.setStyleSheet("""
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #ea580c, stop:1 #dc2626);
                color: white;
                border: none;
                border-radius: 8px;
                padding: 12px 24px;
                font-size: 14px;
                font-weight: bold;
                margin-top: 10px;
            }
            QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #f97316, stop:1 #ea580c);
            }
        """)
        convert_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        panel_layout.addWidget(convert_btn)
        
        panel_layout.addStretch()
        
        return panel