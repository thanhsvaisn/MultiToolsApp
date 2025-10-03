"""
Khởi tạo ứng dụng và các dịch vụ
"""

import logging
import sys
from pathlib import Path

from app.config import config

class Startup:
    """Quản lý khởi tạo ứng dụng"""
    
    def __init__(self):
        self.logger = None
    
    def initialize(self) -> bool:
        """Khởi tạo tất cả dịch vụ ứng dụng"""
        try:
            # Thiết lập logging
            self._setup_logging()
            
            # Kiểm tra dependencies
            if not self._check_dependencies():
                return False
            
            # Khởi tạo database
            self._init_database()
            
            # Khởi tạo theme
            self._init_theme()
            
            self.logger.info("Ứng dụng khởi tạo thành công")
            return True
            
        except Exception as e:
            print(f"Lỗi khởi tạo ứng dụng: {e}")
            return False
    
    def _setup_logging(self):
        """Thiết lập hệ thống logging"""
        log_dir = config.BASE_DIR / "logs"
        log_dir.mkdir(exist_ok=True)
        
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler(log_dir / "app.log", encoding='utf-8'),
                logging.StreamHandler(sys.stdout)
            ]
        )
        
        self.logger = logging.getLogger("MultiToolsApp")
    
    def _check_dependencies(self) -> bool:
        """Kiểm tra dependencies và môi trường"""
        try:
            # Kiểm tra PyQt6
            from PyQt6 import QtCore
            self.logger.info(f"PyQt6 version: {QtCore.QT_VERSION_STR}")
            
            # Kiểm tra thư mục assets
            if not config.ASSETS_DIR.exists():
                self.logger.warning("Thư mục assets không tồn tại")
                # Tạo thư mục assets mẫu
                self._create_sample_assets()
            
            return True
            
        except ImportError as e:
            self.logger.error(f"Thiếu dependency: {e}")
            return False
    
    def _create_sample_assets(self):
        """Tạo cấu trúc thư mục assets mẫu"""
        self.logger.info("Tạo cấu trúc thư mục assets mẫu...")
        
        # Tạo thư mục
        config.ICONS_DIR.mkdir(parents=True, exist_ok=True)
        config.LOGO_DIR.mkdir(parents=True, exist_ok=True)
        config.THEMES_DIR.mkdir(parents=True, exist_ok=True)
        
        # Tạo file theme mẫu
        self._create_sample_themes()
        
        self.logger.info("Đã tạo cấu trúc assets mẫu")
    
    def _create_sample_themes(self):
        """Tạo file theme mẫu"""
        light_theme = config.get_path("themes.light")
        dark_theme = config.get_path("themes.dark")
        
        # Light theme
        light_content = """
/* Light Theme - MultiToolsApp */
QMainWindow {
    background: #f8f9fa;
}

QWidget {
    font-family: "Segoe UI", Arial, sans-serif;
}

#ContentArea {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #f7fafc, stop:1 #edf2f7);
}
"""
        with open(light_theme, 'w', encoding='utf-8') as f:
            f.write(light_content)
        
        # Dark theme  
        dark_content = """
/* Dark Theme - MultiToolsApp */
QMainWindow {
    background: #2d3748;
}

QWidget {
    font-family: "Segoe UI", Arial, sans-serif;
    color: #e2e8f0;
}

#ContentArea {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #2d3748, stop:1 #1a202c);
}
"""
        with open(dark_theme, 'w', encoding='utf-8') as f:
            f.write(dark_content)
    
    def _init_database(self):
        """Khởi tạo database"""
        # TODO: Implement database initialization
        pass
    
    def _init_theme(self):
        """Khởi tạo theme mặc định"""
        # TODO: Implement theme loading
        pass