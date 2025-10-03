"""
Cấu hình ứng dụng và quản lý đường dẫn
"""

import os
from pathlib import Path
from dataclasses import dataclass
from typing import Dict, Any

@dataclass
class AppConfig:
    """Cấu hình chính của ứng dụng"""
    APP_NAME = "MultiToolsApp"
    APP_VERSION = "1.0.0"
    ORGANIZATION_NAME = "ThanhDZ"
    
    # Kích thước cửa sổ
    WINDOW_WIDTH = 1280
    WINDOW_HEIGHT = 720
    MIN_WIDTH = 1024
    MIN_HEIGHT = 576
    
    # Theme
    DEFAULT_THEME = "light"
    THEMES = ["light", "dark"]
    
    # Ngôn ngữ
    DEFAULT_LANGUAGE = "vi"
    LANGUAGES = ["vi", "en"]
    
    # Default page
    DEFAULT_PAGE = "Capcut"

class PathConfig:
    """Quản lý đường dẫn ứng dụng"""
    
    def __init__(self):
        self.BASE_DIR = Path(__file__).parent.parent.parent
        self.SRC_DIR = self.BASE_DIR / "src"
        self.ASSETS_DIR = self.BASE_DIR / "assets"
        
        # Đường dẫn assets
        self.ICONS_DIR = self.ASSETS_DIR / "icons"
        self.LOGO_DIR = self.ASSETS_DIR / "logo"
        self.THEMES_DIR = self.ASSETS_DIR / "themes"
        self.VIDEOS_DIR = self.ASSETS_DIR / "sample_videos"
        
        # Đường dẫn resources
        self.RESOURCES_DIR = self.BASE_DIR / "resources"
        self.LOCALES_DIR = self.BASE_DIR / "locales"
        self.TRANSLATIONS_DIR = self.LOCALES_DIR / "translations"
        
        # Đường dẫn data
        self.DATA_DIR = self.SRC_DIR / "data"
        
        # Tạo thư mục nếu chưa tồn tại
        self._create_directories()
    
    def _create_directories(self):
        """Tạo các thư mục cần thiết"""
        directories = [
            self.DATA_DIR,
            self.TRANSLATIONS_DIR
        ]
        
        for directory in directories:
            directory.mkdir(parents=True, exist_ok=True)
    
    @property
    def paths(self) -> Dict[str, Any]:
        """Dictionary chứa tất cả đường dẫn quan trọng"""
        return {
            "logo": self.LOGO_DIR / "logo.png",
            "avatar": self.LOGO_DIR / "avatar.jpg",
            "database": self.DATA_DIR / "app.db",
            "icons": {
                "dark-mode": self.ICONS_DIR / "dark-mode.svg",
                "light-mode": self.ICONS_DIR / "light-mode.svg", 
                "notification": self.ICONS_DIR / "notification.svg",
                "settings": self.ICONS_DIR / "settings.svg",
                "capcut": self.ICONS_DIR / "capcut.svg",
                "download": self.ICONS_DIR / "download.svg",
                "editor": self.ICONS_DIR / "editor.svg",
                "converter": self.ICONS_DIR / "converter.svg",
            },
            "themes": {
                "dark": self.THEMES_DIR / "dark.qss",
                "light": self.THEMES_DIR / "light.qss",
            }
        }
    
    def get_path(self, key: str, default=None):
        """Lấy đường dẫn theo key với fallback"""
        keys = key.split('.')
        value = self.paths
        for k in keys:
            if isinstance(value, dict) and k in value:
                value = value[k]
            else:
                return default
        return value

# Tạo instances toàn cục
app_config = AppConfig()
config = PathConfig()