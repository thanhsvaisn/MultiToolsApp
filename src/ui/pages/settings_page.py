from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                            QPushButton, QFrame, QComboBox, QCheckBox,
                            QSlider, QGroupBox, QScrollArea)
from PyQt6.QtCore import Qt, pyqtSignal

class SettingsPage(QWidget):
    """Trang cài đặt ứng dụng"""
    
    themeChanged = pyqtSignal(bool)
    
    def __init__(self):
        super().__init__()
        self.setup_ui()
    
    def setup_ui(self):
        """Thiết lập giao diện trang cài đặt"""
        # Scroll area for settings
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setStyleSheet("""
            QScrollArea {
                border: none;
                background: transparent;
            }
        """)
        
        # Main widget
        main_widget = QWidget()
        self.main_layout = QVBoxLayout(main_widget)
        self.main_layout.setContentsMargins(30, 20, 30, 20)
        self.main_layout.setSpacing(25)
        
        # Header
        header_label = QLabel("⚙️ Cài Đặt")
        header_label.setStyleSheet("""
            QLabel {
                font-size: 28px;
                font-weight: bold;
                color: #1e293b;
            }
        """)
        self.main_layout.addWidget(header_label)
        
        # Settings sections
        self.setup_appearance_section()
        self.setup_general_section()
        self.setup_video_section()
        self.setup_about_section()
        
        self.main_layout.addStretch()
        
        scroll_area.setWidget(main_widget)
        
        layout = QVBoxLayout(self)
        layout.addWidget(scroll_area)
    
    def setup_appearance_section(self):
        """Thiết lập phần cài đặt giao diện"""
        group = QGroupBox("Giao Diện")
        group.setStyleSheet("""
            QGroupBox {
                font-size: 16px;
                font-weight: bold;
                color: #334155;
                border: 2px solid #cbd5e1;
                border-radius: 8px;
                margin-top: 10px;
                padding-top: 10px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px 0 5px;
            }
        """)
        
        layout = QVBoxLayout(group)
        layout.setSpacing(15)
        
        # Theme selection
        theme_layout = QHBoxLayout()
        theme_label = QLabel("Chế độ:")
        theme_label.setStyleSheet("color: #64748b;")
        theme_layout.addWidget(theme_label)
        
        self.theme_combo = QComboBox()
        self.theme_combo.addItems(["Sáng", "Tối", "Tự động"])
        self.theme_combo.setStyleSheet("""
            QComboBox {
                background: white;
                border: 2px solid #cbd5e1;
                border-radius: 6px;
                padding: 6px 12px;
                min-width: 120px;
            }
        """)
        self.theme_combo.currentTextChanged.connect(self.on_theme_changed)
        theme_layout.addWidget(self.theme_combo)
        theme_layout.addStretch()
        layout.addLayout(theme_layout)
        
        # Language selection
        lang_layout = QHBoxLayout()
        lang_label = QLabel("Ngôn ngữ:")
        lang_label.setStyleSheet("color: #64748b;")
        lang_layout.addWidget(lang_label)
        
        self.lang_combo = QComboBox()
        self.lang_combo.addItems(["Tiếng Việt", "English", "日本語"])
        self.lang_combo.setStyleSheet(self.theme_combo.styleSheet())
        lang_layout.addWidget(self.lang_combo)
        lang_layout.addStretch()
        layout.addLayout(lang_layout)
        
        # Font size
        font_layout = QHBoxLayout()
        font_label = QLabel("Cỡ chữ:")
        font_label.setStyleSheet("color: #64748b;")
        font_layout.addWidget(font_label)
        
        self.font_slider = QSlider(Qt.Orientation.Horizontal)
        self.font_slider.setRange(10, 16)
        self.font_slider.setValue(12)
        self.font_slider.setStyleSheet("""
            QSlider::groove:horizontal {
                background: #cbd5e1;
                height: 4px;
                border-radius: 2px;
            }
            QSlider::handle:horizontal {
                background: #3b82f6;
                width: 16px;
                height: 16px;
                border-radius: 8px;
                margin: -6px 0;
            }
        """)
        font_layout.addWidget(self.font_slider)
        
        self.font_size_label = QLabel("12px")
        self.font_size_label.setStyleSheet("color: #64748b; min-width: 40px;")
        font_layout.addWidget(self.font_size_label)
        font_layout.addStretch()
        layout.addLayout(font_layout)
        
        self.main_layout.addWidget(group)
    
    def setup_general_section(self):
        """Thiết lập phần cài đặt chung"""
        group = QGroupBox("Chung")
        group.setStyleSheet(self.styleSheet())
        
        layout = QVBoxLayout(group)
        layout.setSpacing(15)
        
        # Startup options
        self.startup_check = QCheckBox("Khởi chạy cùng hệ thống")
        self.startup_check.setStyleSheet("color: #64748b;")
        layout.addWidget(self.startup_check)
        
        self.auto_update = QCheckBox("Tự động cập nhật")
        self.auto_update.setChecked(True)
        self.auto_update.setStyleSheet("color: #64748b;")
        layout.addWidget(self.auto_update)
        
        self.minimize_to_tray = QCheckBox("Thu nhỏ vào khay hệ thống")
        self.minimize_to_tray.setChecked(True)
        self.minimize_to_tray.setStyleSheet("color: #64748b;")
        layout.addWidget(self.minimize_to_tray)
        
        # Default download location
        location_layout = QHBoxLayout()
        location_label = QLabel("Thư mục download:")
        location_label.setStyleSheet("color: #64748b;")
        location_layout.addWidget(location_label)
        
        location_btn = QPushButton("Thay đổi...")
        location_btn.setStyleSheet("""
            QPushButton {
                background: #f1f5f9;
                color: #475569;
                border: 2px solid #cbd5e1;
                border-radius: 6px;
                padding: 6px 12px;
            }
            QPushButton:hover {
                background: #e2e8f0;
            }
        """)
        location_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        location_layout.addWidget(location_btn)
        location_layout.addStretch()
        layout.addLayout(location_layout)
        
        self.main_layout.addWidget(group)
    
    def setup_video_section(self):
        """Thiết lập phần cài đặt video"""
        group = QGroupBox("Video")
        group.setStyleSheet(self.styleSheet())
        
        layout = QVBoxLayout(group)
        layout.setSpacing(15)
        
        # Default format
        format_layout = QHBoxLayout()
        format_label = QLabel("Định dạng mặc định:")
        format_label.setStyleSheet("color: #64748b;")
        format_layout.addWidget(format_label)
        
        self.default_format = QComboBox()
        self.default_format.addItems(["MP4", "MOV", "AVI", "MKV"])
        self.default_format.setStyleSheet(self.theme_combo.styleSheet())
        format_layout.addWidget(self.default_format)
        format_layout.addStretch()
        layout.addLayout(format_layout)
        
        # Quality options
        self.high_quality = QCheckBox("Luôn sử dụng chất lượng cao")
        self.high_quality.setChecked(True)
        self.high_quality.setStyleSheet("color: #64748b;")
        layout.addWidget(self.high_quality)
        
        self.keep_original = QCheckBox("Giữ bản gốc khi convert")
        self.keep_original.setChecked(False)
        self.keep_original.setStyleSheet("color: #64748b;")
        layout.addWidget(self.keep_original)
        
        self.auto_optimize = QCheckBox("Tự động tối ưu video")
        self.auto_optimize.setChecked(True)
        self.auto_optimize.setStyleSheet("color: #64748b;")
        layout.addWidget(self.auto_optimize)
        
        self.main_layout.addWidget(group)
    
    def setup_about_section(self):
        """Thiết lập phần thông tin"""
        group = QGroupBox("Thông Tin Ứng Dụng")
        group.setStyleSheet(self.styleSheet())
        
        layout = QVBoxLayout(group)
        layout.setSpacing(12)
        
        # App info
        app_info = [
            ("Phiên bản:", "1.0.0"),
            ("Nhà phát triển:", "ThanhDZ"),
            ("Ngày build:", "2024-01-01"),
            ("Giấy phép:", "MIT License")
        ]
        
        for label, value in app_info:
            info_layout = QHBoxLayout()
            info_label = QLabel(label)
            info_label.setStyleSheet("color: #64748b; font-weight: bold;")
            info_layout.addWidget(info_label)
            
            value_label = QLabel(value)
            value_label.setStyleSheet("color: #475569;")
            info_layout.addWidget(value_label)
            info_layout.addStretch()
            layout.addLayout(info_layout)
        
        # Buttons
        buttons_layout = QHBoxLayout()
        
        update_btn = QPushButton("🔍 Kiểm Tra Cập Nhật")
        self.style_action_button(update_btn)
        buttons_layout.addWidget(update_btn)
        
        about_btn = QPushButton("ℹ️ Giới Thiệu")
        self.style_action_button(about_btn)
        buttons_layout.addWidget(about_btn)
        
        layout.addLayout(buttons_layout)
        
        self.main_layout.addWidget(group)
    
    def style_action_button(self, button):
        """Áp dụng style cho nút hành động"""
        button.setStyleSheet("""
            QPushButton {
                background: #f1f5f9;
                color: #475569;
                border: 2px solid #cbd5e1;
                border-radius: 6px;
                padding: 8px 16px;
                font-weight: bold;
            }
            QPushButton:hover {
                background: #e2e8f0;
                border: 2px solid #94a3b8;
            }
        """)
        button.setCursor(Qt.CursorShape.PointingHandCursor)
    
    def on_theme_changed(self, theme):
        """Xử lý thay đổi theme"""
        is_dark = theme == "Tối"
        self.themeChanged.emit(is_dark)