"""
File Utilities - Các tiện ích xử lý file
"""

import os
import shutil
from pathlib import Path
from typing import List, Optional

def ensure_directory(path: Path) -> bool:
    """Đảm bảo thư mục tồn tại"""
    try:
        path.mkdir(parents=True, exist_ok=True)
        return True
    except Exception as e:
        print(f"Lỗi tạo thư mục {path}: {e}")
        return False

def get_file_size(file_path: Path) -> int:
    """Lấy kích thước file theo bytes"""
    try:
        return file_path.stat().st_size
    except Exception as e:
        print(f"Lỗi lấy kích thước file {file_path}: {e}")
        return 0

def format_file_size(size_bytes: int) -> str:
    """Định dạng kích thước file"""
    if size_bytes == 0:
        return "0 B"
    
    size_names = ["B", "KB", "MB", "GB"]
    i = 0
    while size_bytes >= 1024 and i < len(size_names) - 1:
        size_bytes /= 1024.0
        i += 1
    
    return f"{size_bytes:.2f} {size_names[i]}"

def get_video_duration(file_path: Path) -> Optional[float]:
    """Lấy thời lượng video (placeholder)"""
    # TODO: Implement using ffmpeg or other library
    return None

def is_video_file(file_path: Path) -> bool:
    """Kiểm tra xem file có phải là video không"""
    video_extensions = {'.mp4', '.avi', '.mov', '.mkv', '.wmv', '.flv', '.webm', '.m4v'}
    return file_path.suffix.lower() in video_extensions

def safe_delete(file_path: Path) -> bool:
    """Xóa file an toàn"""
    try:
        if file_path.exists():
            file_path.unlink()
            return True
    except Exception as e:
        print(f"Lỗi xóa file {file_path}: {e}")
    return False

def copy_file(source: Path, destination: Path) -> bool:
    """Copy file với xử lý lỗi"""
    try:
        shutil.copy2(source, destination)
        return True
    except Exception as e:
        print(f"Lỗi copy file {source} -> {destination}: {e}")
        return False

def get_files_in_directory(directory: Path, extensions: List[str] = None) -> List[Path]:
    """Lấy danh sách file trong thư mục"""
    if not directory.exists():
        return []
    
    files = []
    for item in directory.iterdir():
        if item.is_file():
            if extensions is None or item.suffix.lower() in extensions:
                files.append(item)
    
    return files