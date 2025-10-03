from PyQt6.QtWidgets import (QMainWindow, QVBoxLayout, QWidget, QLabel, 
                            QStackedWidget, QHBoxLayout, QStatusBar)
from PyQt6.QtCore import Qt, pyqtSlot, QPropertyAnimation, QEasingCurve
from PyQt6.QtGui import QFont

from app.config import config, app_config
from ui.qwidgets.navbar import Navbar
from ui.qwidgets.statusbar import StatusBar
from ui.pages.capcut_integration_page import CapcutIntegrationPage
from ui.pages.video_converter_page import VideoConverterPage
from ui.pages.download_page import DownloadPage
from ui.pages.editor_page import EditorPage
from ui.pages.settings_page import SettingsPage

class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()
        self.current_theme = app_config.DEFAULT_THEME
        self.setup_window()
        self.setup_ui()
        self.connect_signals()
    
    def setup_window(self):
        self.setWindowTitle(f"{app_config.APP_NAME} v{app_config.APP_VERSION}")
        
        self.resize(app_config.WINDOW_WIDTH, app_config.WINDOW_HEIGHT)
        self.setMinimumSize(app_config.MIN_WIDTH, app_config.MIN_HEIGHT)
        
        self.center_window()
        
        self.setWindowIcon(self.style().standardIcon(self.style().StandardPixmap.SP_ComputerIcon))
    
    def center_window(self):
        screen = self.screen().availableGeometry()
        size = self.geometry()
        self.move(
            (screen.width() - size.width()) // 2,
            (screen.height() - size.height()) // 2
        )
    
    def setup_ui(self):

        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Main layout
        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)
        
        # Navbar
        self.navbar = Navbar(title_app=app_config.APP_NAME)
        main_layout.addWidget(self.navbar)
        
        # Content area
        self.setup_content_area()
        main_layout.addWidget(self.content_area, 1)
        
        # Status bar
        self.status_bar = StatusBar()
        self.setStatusBar(self.status_bar)
        
        # Apply initial theme
        self.apply_theme(self.current_theme)
        
        # Set Capcut as default page
        self.navbar.set_current_tool("Capcut")
    
    def setup_content_area(self):
        self.content_area = QWidget()
        self.content_area.setObjectName("ContentArea")
        
        content_layout = QVBoxLayout(self.content_area)
        content_layout.setContentsMargins(0, 0, 0, 0)
        content_layout.setSpacing(0)
        
        # Stacked widget for pages
        self.stacked_widget = QStackedWidget()
        content_layout.addWidget(self.stacked_widget)
        
        # Create and add pages
        self.setup_pages()
    
    def setup_pages(self):
        # Tool pages
        self.capcut_page = CapcutIntegrationPage()
        self.stacked_widget.addWidget(self.capcut_page)
        
        self.download_page = DownloadPage()
        self.stacked_widget.addWidget(self.download_page)
        
        self.editor_page = EditorPage()
        self.stacked_widget.addWidget(self.editor_page)
        
        self.converter_page = VideoConverterPage()
        self.stacked_widget.addWidget(self.converter_page)
        
        # Settings page
        self.settings_page = SettingsPage()
        self.stacked_widget.addWidget(self.settings_page)
    
    def connect_signals(self):
        # Navbar signals
        self.navbar.toolSelected.connect(self.on_tool_selected)
        self.navbar.themeChanged.connect(self.on_theme_changed)
        self.navbar.notificationClicked.connect(self.on_notification_clicked)
        self.navbar.settingsClicked.connect(self.on_settings_clicked)
        self.navbar.avatarClicked.connect(self.on_avatar_clicked)
        
        # Settings page signals
        self.settings_page.themeChanged.connect(self.on_theme_changed)
    
    @pyqtSlot(str)
    def on_tool_selected(self, tool_name):
        """Xử lý khi chọn công cụ từ navbar"""
        page_map = {
            "Capcut": self.capcut_page,
            "Download": self.download_page, 
            "Editor": self.editor_page,
            "Converter": self.converter_page,
            "Settings": self.settings_page
        }
        
        if tool_name in page_map:
            self.switch_to_page(page_map[tool_name])
            self.status_bar.show_message(f"Đã mở: {tool_name}")
    
    def switch_to_page(self, page):
        """Chuyển đến trang với hiệu ứng"""
        current_index = self.stacked_widget.currentIndex()
        target_index = self.stacked_widget.indexOf(page)
        
        if current_index != target_index:
            self.stacked_widget.setCurrentWidget(page)
            self.apply_page_transition()
    
    def apply_page_transition(self):
        """Áp dụng hiệu ứng chuyển trang"""
        # Có thể thêm animation ở đây
        pass
    
    @pyqtSlot(bool)
    def on_theme_changed(self, is_dark_mode):
        """Xử lý thay đổi theme"""
        theme = "dark" if is_dark_mode else "light"
        self.apply_theme(theme)
        self.current_theme = theme
        
        self.status_bar.show_message(
            f"Đã chuyển sang chế độ {'tối' if is_dark_mode else 'sáng'}"
        )
    
    def apply_theme(self, theme_name):
        """Áp dụng theme cho ứng dụng"""
        theme_file = config.get_path(f"themes.{theme_name}")
        
        if theme_file and theme_file.exists():
            try:
                with open(theme_file, 'r', encoding='utf-8') as f:
                    stylesheet = f.read()
                self.setStyleSheet(stylesheet)
            except Exception as e:
                print(f"Lỗi tải theme {theme_name}: {e}")
    
    @pyqtSlot()
    def on_notification_clicked(self):
        """Xử lý click thông báo"""
        self.status_bar.show_message("Mở khu vực thông báo", 3000)
        # TODO: Hiển thị dialog thông báo
    
    @pyqtSlot()
    def on_settings_clicked(self):
        """Xử lý click cài đặt"""
        self.switch_to_page(self.settings_page)
        self.status_bar.show_message("Mở cài đặt")
    
    @pyqtSlot()
    def on_avatar_clicked(self):
        """Xử lý click avatar"""
        self.status_bar.show_message("Mở hồ sơ người dùng", 3000)
        # TODO: Hiển thị dialog profile