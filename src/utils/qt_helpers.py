"""
Qt Helpers - Các tiện ích hỗ trợ cho PyQt6
"""

import os
from PyQt6.QtCore import Qt, QSize
from PyQt6.QtGui import QPixmap, QIcon, QPainter, QPainterPath
from PyQt6.QtSvg import QSvgRenderer
from PyQt6.QtWidgets import QApplication

def load_icon(path, size=24, color=None):
    """Load icon từ file SVG hoặc PNG với khả năng đổi màu"""
    if not path or not os.path.exists(path):
        return QIcon()
    
    try:
        if path.lower().endswith('.svg'):
            # Xử lý SVG
            renderer = QSvgRenderer(path)
            if renderer.isValid():
                pixmap = QPixmap(size, size)
                pixmap.fill(Qt.GlobalColor.transparent)
                
                painter = QPainter(pixmap)
                renderer.render(painter)
                painter.end()
                
                return QIcon(pixmap)
        else:
            # Xử lý PNG/JPG
            pixmap = QPixmap(path)
            if not pixmap.isNull():
                scaled_pixmap = pixmap.scaled(
                    size, size, 
                    Qt.AspectRatioMode.KeepAspectRatio,
                    Qt.TransformationMode.SmoothTransformation
                )
                return QIcon(scaled_pixmap)
    except Exception as e:
        print(f"Lỗi load icon {path}: {e}")
    
    return QIcon()

def create_rounded_pixmap(path, size=40):
    """Tạo pixmap bo tròn (cho avatar)"""
    if not path or not os.path.exists(path):
        return create_default_avatar(size)
    
    try:
        pixmap = QPixmap(path)
        if pixmap.isNull():
            return create_default_avatar(size)
        
        # Scale ảnh
        scaled_pixmap = pixmap.scaled(
            size, size,
            Qt.AspectRatioMode.KeepAspectRatio,
            Qt.TransformationMode.SmoothTransformation
        )
        
        # Tạo mask bo tròn
        rounded_pixmap = QPixmap(size, size)
        rounded_pixmap.fill(Qt.GlobalColor.transparent)
        
        painter = QPainter(rounded_pixmap)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        
        # Vẽ path bo tròn
        path = QPainterPath()
        path.addEllipse(0, 0, size, size)
        painter.setClipPath(path)
        painter.drawPixmap(0, 0, scaled_pixmap)
        painter.end()
        
        return rounded_pixmap
    except Exception as e:
        print(f"Lỗi tạo rounded pixmap: {e}")
        return create_default_avatar(size)

def create_default_avatar(size=40):
    """Tạo avatar mặc định"""
    pixmap = QPixmap(size, size)
    pixmap.fill(Qt.GlobalColor.transparent)
    
    painter = QPainter(pixmap)
    painter.setRenderHint(QPainter.RenderHint.Antialiasing)
    
    # Vẽ hình tròn nền
    painter.setBrush(Qt.GlobalColor.darkGray)
    painter.setPen(Qt.GlobalColor.lightGray)
    painter.drawEllipse(2, 2, size-4, size-4)
    
    # Vẽ icon user
    painter.setPen(Qt.GlobalColor.white)
    painter.drawText(pixmap.rect(), Qt.AlignmentFlag.AlignCenter, "👤")
    painter.end()
    
    return pixmap

def remove_white_background(pixmap, threshold=240):
    """Xóa nền trắng khỏi pixmap"""
    if pixmap.isNull():
        return pixmap
        
    try:
        image = pixmap.toImage()
        image = image.convertToFormat(image.Format.Format_ARGB32)
        
        for x in range(image.width()):
            for y in range(image.height()):
                color = image.pixelColor(x, y)
                if (color.red() > threshold and 
                    color.green() > threshold and 
                    color.blue() > threshold):
                    color.setAlpha(0)
                    image.setPixelColor(x, y, color)
        
        return QPixmap.fromImage(image)
    except Exception as e:
        print(f"Lỗi remove white background: {e}")
        return pixmap

def load_stylesheet(file_path):
    """Load file QSS stylesheet"""
    if not os.path.exists(file_path):
        return ""
    
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read()
    except Exception as e:
        print(f"Lỗi load stylesheet {file_path}: {e}")
        return ""

def center_window(window):
    """Căn giữa cửa sổ trên màn hình"""
    screen = QApplication.primaryScreen().availableGeometry()
    size = window.geometry()
    window.move(
        (screen.width() - size.width()) // 2,
        (screen.height() - size.height()) // 2
    )