from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                            QPushButton, QFrame, QSlider, QComboBox)
from PyQt6.QtCore import Qt

class EditorPage(QWidget):
    """Trang chỉnh sửa video"""
    
    def __init__(self):
        super().__init__()
        self.setup_ui()
    
    def setup_ui(self):
        """Thiết lập giao diện trang editor"""
        layout = QVBoxLayout(self)
        layout.setContentsMargins(30, 20, 30, 20)
        layout.setSpacing(20)
        
        # Header
        header_label = QLabel("✂️ Video Editor")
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
        desc_label = QLabel("Công cụ chỉnh sửa video cơ bản với các tính năng thiết yếu")
        desc_label.setStyleSheet("""
            QLabel {
                font-size: 16px;
                color: #64748b;
                margin-bottom: 30px;
            }
        """)
        layout.addWidget(desc_label)
        
        # Main editor area
        self.setup_editor_area(layout)
    
    def setup_editor_area(self, layout):
        """Thiết lập vùng editor chính"""
        # Main container
        main_container = QHBoxLayout()
        main_container.setSpacing(20)
        
        # Left panel - Video preview
        left_panel = self.setup_preview_panel()
        main_container.addWidget(left_panel, 2)
        
        # Right panel - Editing tools
        right_panel = self.setup_tools_panel()
        main_container.addWidget(right_panel, 1)
        
        layout.addLayout(main_container)
    
    def setup_preview_panel(self):
        """Thiết lập panel preview video"""
        panel = QFrame()
        panel.setStyleSheet("""
            QFrame {
                background: #000000;
                border: 3px solid #374151;
                border-radius: 8px;
                min-height: 400px;
            }
        """)
        
        panel_layout = QVBoxLayout(panel)
        panel_layout.setContentsMargins(0, 0, 0, 0)
        
        # Preview placeholder
        preview_label = QLabel("🎬 Vùng Preview Video")
        preview_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        preview_label.setStyleSheet("""
            QLabel {
                color: #9ca3af;
                font-size: 18px;
                font-weight: bold;
                background: transparent;
            }
        """)
        panel_layout.addWidget(preview_label)
        
        # Timeline placeholder
        timeline = QFrame()
        timeline.setStyleSheet("""
            QFrame {
                background: #1f2937;
                border-top: 2px solid #374151;
                min-height: 80px;
            }
        """)
        panel_layout.addWidget(timeline)
        
        return panel
    
    def setup_tools_panel(self):
        """Thiết lập panel công cụ chỉnh sửa"""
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
        
        # Import section
        import_section = QLabel("Import Video")
        import_section.setStyleSheet("""
            QLabel {
                font-size: 16px;
                font-weight: bold;
                color: #334155;
            }
        """)
        panel_layout.addWidget(import_section)
        
        import_btn = QPushButton("📁 Chọn Video")
        import_btn.setStyleSheet("""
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
        import_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        panel_layout.addWidget(import_btn)
        
        # Editing tools section
        tools_section = QLabel("Công Cụ Chỉnh Sửa")
        tools_section.setStyleSheet("""
            QLabel {
                font-size: 16px;
                font-weight: bold;
                color: #334155;
                margin-top: 20px;
            }
        """)
        panel_layout.addWidget(tools_section)
        
        # Cut tool
        cut_btn = QPushButton("✂️ Cắt Video")
        self.style_tool_button(cut_btn)
        panel_layout.addWidget(cut_btn)
        
        # Trim tool
        trim_btn = QPushButton("🎞️ Trim")
        self.style_tool_button(trim_btn)
        panel_layout.addWidget(trim_btn)
        
        # Merge tool
        merge_btn = QPushButton("🔀 Ghép Video")
        self.style_tool_button(merge_btn)
        panel_layout.addWidget(merge_btn)
        
        # Effects section
        effects_section = QLabel("Hiệu Ứng")
        effects_section.setStyleSheet("""
            QLabel {
                font-size: 16px;
                font-weight: bold;
                color: #334155;
                margin-top: 20px;
            }
        """)
        panel_layout.addWidget(effects_section)
        
        # Brightness slider
        brightness_layout = QHBoxLayout()
        brightness_label = QLabel("Độ sáng:")
        brightness_label.setStyleSheet("color: #64748b;")
        brightness_layout.addWidget(brightness_label)
        
        brightness_slider = QSlider(Qt.Orientation.Horizontal)
        brightness_slider.setStyleSheet("""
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
        brightness_layout.addWidget(brightness_slider)
        panel_layout.addLayout(brightness_layout)
        
        # Contrast slider
        contrast_layout = QHBoxLayout()
        contrast_label = QLabel("Độ tương phản:")
        contrast_label.setStyleSheet("color: #64748b;")
        contrast_layout.addWidget(contrast_label)
        
        contrast_slider = QSlider(Qt.Orientation.Horizontal)
        contrast_slider.setStyleSheet(brightness_slider.styleSheet())
        contrast_layout.addWidget(contrast_slider)
        panel_layout.addLayout(contrast_layout)
        
        # Export section
        export_section = QLabel("Export")
        export_section.setStyleSheet("""
            QLabel {
                font-size: 16px;
                font-weight: bold;
                color: #334155;
                margin-top: 20px;
            }
        """)
        panel_layout.addWidget(export_section)
        
        export_btn = QPushButton("💾 Export Video")
        export_btn.setStyleSheet("""
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #dc2626, stop:1 #b91c1c);
                color: white;
                border: none;
                border-radius: 6px;
                padding: 12px 16px;
                font-weight: bold;
                font-size: 14px;
            }
            QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #ef4444, stop:1 #dc2626);
            }
        """)
        export_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        panel_layout.addWidget(export_btn)
        
        panel_layout.addStretch()
        
        return panel
    
    def style_tool_button(self, button):
        """Áp dụng style cho nút công cụ"""
        button.setStyleSheet("""
            QPushButton {
                background: #f1f5f9;
                color: #475569;
                border: 2px solid #cbd5e1;
                border-radius: 6px;
                padding: 10px 16px;
                text-align: left;
            }
            QPushButton:hover {
                background: #e2e8f0;
                border: 2px solid #94a3b8;
            }
        """)
        button.setCursor(Qt.CursorShape.PointingHandCursor)