"""
Logger - Hệ thống ghi log cho ứng dụng
"""

import logging
import sys
from pathlib import Path
from datetime import datetime

def setup_logger(name="MultiToolsApp", log_level=logging.INFO):
    """Thiết lập logger cho ứng dụng"""
    
    # Tạo logger
    logger = logging.getLogger(name)
    logger.setLevel(log_level)
    
    # Đảm bảo không thêm handler nhiều lần
    if logger.handlers:
        return logger
    
    # Định dạng log
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    
    # Handler cho console
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(log_level)
    console_handler.setFormatter(formatter)
    
    # Handler cho file
    log_dir = Path(__file__).parent.parent.parent / "logs"
    log_dir.mkdir(exist_ok=True)
    
    log_file = log_dir / f"app_{datetime.now().strftime('%Y%m%d')}.log"
    file_handler = logging.FileHandler(log_file, encoding='utf-8')
    file_handler.setLevel(logging.INFO)
    file_handler.setFormatter(formatter)
    
    # Thêm handlers vào logger
    logger.addHandler(console_handler)
    logger.addHandler(file_handler)
    
    return logger

# Tạo logger mặc định
logger = setup_logger()