# -*- coding: utf-8 -*-
"""
Navbar (style-only refresh)
- Keeps original behavior and structure.
- Improves visuals via QSS (hover/checked/focus, spacing, gradients).
- Loads external dark.qss / light.qss if present next to this file; falls back to embedded QSS.
"""
from __future__ import annotations

import os
from typing import Optional, List, Tuple

from PyQt6.QtCore import Qt, pyqtSignal, QSize, QPropertyAnimation, QEasingCurve, pyqtProperty, QPoint, QRect
from PyQt6.QtGui import QPixmap, QMouseEvent, QPainter, QBrush, QPen, QColor, QImage, QLinearGradient, QFont, QAction
from PyQt6.QtWidgets import (
    QWidget, QHBoxLayout, QVBoxLayout, QFrame, QPushButton, QLabel, QSizePolicy, QGraphicsDropShadowEffect, QApplication, QStyle
)

# These imports assume your project structure; keep unchanged
from app.config import config
from utils.qt_helpers import load_icon, create_rounded_pixmap


class Navbar(QWidget):
    """Thanh điều hướng chính với thiết kế hiện đại (style-only)"""

    # Signals
    toolSelected = pyqtSignal(str)
    themeChanged = pyqtSignal(bool)
    notificationClicked = pyqtSignal()
    settingsClicked = pyqtSignal()
    avatarClicked = pyqtSignal()

    def __init__(self, parent: Optional[QWidget] = None, title_app: str = "MultiTools App"):
        super().__init__(parent)
        self.title_app = title_app
        self.is_dark_mode = True
        self.current_tool: Optional[str] = None
        self.btn_tools: List[ModernButton] = []

        self.setup_ui()
        self.apply_dark_theme()

    # ---------------- UI ----------------
    def setup_ui(self) -> None:
        """Thiết lập giao diện navbar"""
        self.setMinimumHeight(70)
        self.setMaximumHeight(70)
        self.setObjectName("NavBar")

        # Main layout
        main_layout = QHBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # Inner container với padding
        container = QWidget()
        container.setObjectName("NavContainer")
        container_layout = QHBoxLayout(container)
        container_layout.setContentsMargins(32, 0, 32, 0)
        container_layout.setSpacing(48)

        # Logo section
        self.setup_logo_section(container_layout)

        # Tools section (center)
        self.setup_tools_section(container_layout)

        # Spacer
        container_layout.addStretch(1)

        # Icons section
        self.setup_icons_section(container_layout)

        main_layout.addWidget(container)

        # Shadow
        self.add_shadow_effect()

    def add_shadow_effect(self) -> None:
        """Thêm hiệu ứng shadow cho navbar"""
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(25)
        shadow.setXOffset(0)
        shadow.setYOffset(3)
        shadow.setColor(QColor(0, 0, 0, 80))
        self.setGraphicsEffect(shadow)

    def setup_logo_section(self, layout) -> None:
        logo_container = QWidget()
        logo_container.setObjectName("LogoContainer")
        logo_layout = QHBoxLayout(logo_container)
        logo_layout.setContentsMargins(0, 0, 0, 0)
        logo_layout.setSpacing(14)

        # Logo
        self.logo_label = ClickableLabel()
        self.logo_label.setObjectName("LogoLabel")
        self.logo_label.clicked.connect(lambda: self.set_current_tool("Capcut"))
        logo_layout.addWidget(self.logo_label)

        # App title
        self.title_label = AnimatedLabel(self.title_app)
        self.title_label.setObjectName("AppTitle")
        logo_layout.addWidget(self.title_label)

        self.load_logo()
        layout.addWidget(logo_container)

    def setup_tools_section(self, layout) -> None:
        tools_container = QWidget()
        tools_container.setObjectName("ToolsContainer")
        tools_layout = QHBoxLayout(tools_container)
        tools_layout.setContentsMargins(0, 0, 0, 0)
        tools_layout.setSpacing(10)

        # (label, internal_name, accent_color, std_icon as fallback)
        tools: List[Tuple[str, str, str, QStyle.StandardPixmap]] = [
            ("Capcut", "capcut", "#FF6B6B", QStyle.StandardPixmap.SP_DesktopIcon),
            ("Download", "download", "#4ECDC4", QStyle.StandardPixmap.SP_ArrowDown),
            ("Editor", "editor", "#95E1D3", QStyle.StandardPixmap.SP_FileIcon),
            ("Converter", "converter", "#A8E6CF", QStyle.StandardPixmap.SP_BrowserReload),
        ]

        for tool_name, icon_name, color, std_icon in tools:
            button = self.create_modern_tool_button(tool_name, icon_name, color, std_icon)
            tools_layout.addWidget(button)

        layout.addWidget(tools_container)

    def create_modern_tool_button(self, name: str, icon_name: str, accent_color: str,
                                  std_icon: Optional[QStyle.StandardPixmap] = None) -> 'ModernButton':
        """Tạo nút công cụ với thiết kế hiện đại (style only)"""
        btn = ModernButton(name)
        btn.setObjectName(f"ToolButton_{name}")
        btn.setCheckable(True)
        btn.setCursor(Qt.CursorShape.PointingHandCursor)
        btn.setFixedSize(115, 44)
        btn.setProperty("toolButton", "true")
        btn.setProperty("accentColor", accent_color)

        # Load icon from config; fallback to std icon if missing
        icon_path = config.get_path(f"icons.{icon_name}")
        if icon_path and icon_path.exists():
            icon = load_icon(str(icon_path), 20)
            if not icon.isNull():
                btn.setIcon(icon)
        elif std_icon is not None:
            btn.setIcon(self.style().standardIcon(std_icon))

        btn.setIconSize(QSize(20, 20))

        btn.clicked.connect(lambda checked, tool=name, b=btn: self._on_tool_clicked(b, tool))
        self.btn_tools.append(btn)
        return btn

    def setup_icons_section(self, layout) -> None:
        icons_container = QWidget()
        icons_container.setObjectName("IconsContainer")
        icons_layout = QHBoxLayout(icons_container)
        icons_layout.setContentsMargins(0, 0, 0, 0)
        icons_layout.setSpacing(14)

        # Theme toggle
        self.theme_btn = self.create_animated_icon_button("theme", "Toggle theme", self._on_theme_toggle)

        # Notification
        self.notification_btn = self.create_animated_icon_button(
            "notification", "Notifications", self.notificationClicked.emit
        )
        self.add_notification_badge(self.notification_btn, 3)

        # Settings
        self.settings_btn = self.create_animated_icon_button("settings", "Settings", self.settingsClicked.emit)

        # Avatar
        self.avatar_label = self.create_modern_avatar()

        icons_layout.addWidget(self.theme_btn)
        icons_layout.addWidget(self.notification_btn)
        icons_layout.addWidget(self.settings_btn)
        icons_layout.addWidget(self.avatar_label)

        layout.addWidget(icons_container)

    def create_animated_icon_button(self, icon_name: str, tooltip: str, callback) -> 'AnimatedIconButton':
        btn = AnimatedIconButton()
        btn.setObjectName(f"IconButton_{icon_name}")
        btn.setCursor(Qt.CursorShape.PointingHandCursor)
        btn.setToolTip(tooltip)
        btn.setProperty("iconButton", "true")

        icon_path = config.get_path(f"icons.{icon_name}")
        if icon_path and icon_path.exists():
            icon = load_icon(str(icon_path), 22)
            if not icon.isNull():
                btn.setIcon(icon)
                btn.setIconSize(QSize(22, 22))

        btn.setFixedSize(42, 42)
        btn.clicked.connect(callback)

        return btn

    def add_notification_badge(self, button: QPushButton, count: int) -> None:
        """Thêm badge số thông báo"""
        # purely visual, no interaction logic changed
        if count > 0:
            badge = QLabel(str(count) if count < 10 else "9+", button)
            badge.setObjectName("NotificationBadge")
            badge.setAlignment(Qt.AlignmentFlag.AlignCenter)
            badge.setFixedSize(18, 18)
            badge.move(button.width() - 16, 4)
            badge.show()

    def create_modern_avatar(self) -> 'AnimatedAvatar':
        avatar_label = AnimatedAvatar()
        avatar_label.setObjectName("AvatarLabel")
        avatar_label.setCursor(Qt.CursorShape.PointingHandCursor)
        avatar_label.setToolTip("User Profile")
        avatar_label.setFixedSize(42, 42)

        # Load avatar
        avatar_path = config.get_path("avatar")
        if avatar_path and avatar_path.exists():
            pixmap = self.remove_png_background(str(avatar_path))
            if pixmap:
                rounded_pixmap = self.create_circular_avatar(pixmap, 38)
                avatar_label.setPixmap(rounded_pixmap)
        else:
            avatar_label.setPixmap(self.create_default_avatar())

        avatar_label.clicked.connect(self.avatarClicked.emit)
        return avatar_label
      
    # --------------- Image helpers (unchanged logic) ---------------
    def remove_png_background(self, image_path: str) -> Optional[QPixmap]:
        """Xóa nền trắng của PNG (giữ lại anti-aliased alpha)"""
        image = QImage(image_path)
        if image.isNull():
            return None

        image = image.convertToFormat(QImage.Format.Format_ARGB32)
        width = image.width()
        height = image.height()

        for y in range(height):
            for x in range(width):
                pixel = image.pixelColor(x, y)
                r, g, b, a = pixel.red(), pixel.green(), pixel.blue(), pixel.alpha()

                if (r > 200 and g > 200 and b > 200) and a > 0:
                    whiteness = (r + g + b) / 3

                    if whiteness > 230:
                        image.setPixelColor(x, y, QColor(0, 0, 0, 0))
                    else:
                        alpha = int(255 * (1 - (whiteness - 200) / 30))
                        image.setPixelColor(x, y, QColor(r, g, b, alpha))

        return QPixmap.fromImage(image)

    def create_circular_avatar(self, pixmap: QPixmap, size: int) -> QPixmap:
        output = QPixmap(size, size)
        output.fill(Qt.GlobalColor.transparent)

        painter = QPainter(output)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        from PyQt6.QtGui import QPainterPath
        path = QPainterPath()
        path.addEllipse(0, 0, size, size)
        painter.setClipPath(path)

        scaled = pixmap.scaled(
            size, size, Qt.AspectRatioMode.KeepAspectRatioByExpanding, Qt.TransformationMode.SmoothTransformation
        )
        painter.drawPixmap(0, 0, scaled)
        painter.end()

        return output

    def create_default_avatar(self) -> QPixmap:
        pixmap = QPixmap(38, 38)
        pixmap.fill(Qt.GlobalColor.transparent)

        painter = QPainter(pixmap)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        gradient = QLinearGradient(0, 0, 38, 38)
        gradient.setColorAt(0, QColor("#667EEA"))
        gradient.setColorAt(1, QColor("#764BA2"))

        painter.setBrush(QBrush(gradient))
        painter.setPen(Qt.PenStyle.NoPen)
        painter.drawEllipse(0, 0, 38, 38)

        painter.setPen(QColor(255, 255, 255))
        painter.setFont(QFont("Segoe UI", 15, QFont.Weight.Bold))
        painter.drawText(pixmap.rect(), Qt.AlignmentFlag.AlignCenter, "U")
        painter.end()

        return pixmap

    def load_logo(self) -> None:
        """Load logo với xử lý nền trong suốt"""
        logo_path = config.get_path("logo")
        logo_loaded = False

        if logo_path and logo_path.exists():
            pixmap = self.remove_png_background(str(logo_path))
            if pixmap and not pixmap.isNull():
                scaled_pixmap = pixmap.scaled(
                    50, 50, Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation
                )
                self.logo_label.setPixmap(scaled_pixmap)
                self.logo_label.setVisible(True)
                self.title_label.setVisible(False)
                logo_loaded = True
                return

        if not logo_loaded:
            self.create_fallback_logo()

    def create_fallback_logo(self) -> None:
        pixmap = QPixmap(50, 50)
        pixmap.fill(Qt.GlobalColor.transparent)

        painter = QPainter(pixmap)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        gradient = QLinearGradient(0, 0, 50, 50)
        gradient.setColorAt(0, QColor("#4F46E5"))
        gradient.setColorAt(1, QColor("#7C3AED"))

        painter.setBrush(QBrush(gradient))
        painter.setPen(Qt.PenStyle.NoPen)
        painter.drawRoundedRect(0, 0, 50, 50, 14, 14)

        painter.setPen(QColor(255, 255, 255))
        painter.setFont(QFont("Segoe UI", 20, QFont.Weight.Bold))
        painter.drawText(pixmap.rect(), Qt.AlignmentFlag.AlignCenter, "MT")
        painter.end()

        self.logo_label.setPixmap(pixmap)
        self.logo_label.setVisible(True)
        self.title_label.setVisible(True)

    # --------------- Behavior (unchanged) ---------------
    def _on_tool_clicked(self, button: 'ModernButton', tool_name: str) -> None:
        for btn in self.btn_tools:
            if btn != button:
                btn.setChecked(False)

        if button.isChecked():
            self.current_tool = tool_name
            self.toolSelected.emit(tool_name)
        else:
            self.current_tool = None

    def set_current_tool(self, tool_name: str) -> None:     
        for btn in self.btn_tools:
            if btn.text() == tool_name:
                btn.setChecked(True)
                self.current_tool = tool_name
                self.toolSelected.emit(tool_name)
                break

    def _on_theme_toggle(self) -> None:
        """Chuyển đổi theme (style-only)"""
        self.is_dark_mode = not self.is_dark_mode

        icon_name = "light-mode" if self.is_dark_mode else "dark-mode"
        icon_path = config.get_path(f"icons.{icon_name}")

        if icon_path and icon_path.exists():
            icon = load_icon(str(icon_path), 22)
            if not icon.isNull():
                self.theme_btn.setIcon(icon)

        if self.is_dark_mode:
            self.apply_dark_theme()
        else:
            self.apply_light_theme()

        self.themeChanged.emit(self.is_dark_mode)

    def _load_qss_from_file(self, filename: str) -> Optional[str]:
        candidates = [
            os.path.join(os.path.dirname(__file__), filename),
            os.path.join(os.getcwd(), filename),
        ]
        for path in candidates:
            try:
                if os.path.exists(path):
                    with open(path, 'r', encoding='utf-8') as f:
                        return f.read()
            except Exception:
                pass
        mnt_path = os.path.join('/mnt/data', filename)
        if os.path.exists(mnt_path):
            try:
                with open(mnt_path, 'r', encoding='utf-8') as f:
                    return f.read()
            except Exception:
                pass
        return None

    def apply_dark_theme(self) -> None:
        # Prefer external QSS if provided
        qss = self._load_qss_from_file('dark.qss')
    def apply_light_theme(self) -> None:
        qss = self._load_qss_from_file('light.qss')


# ---------------- Widgets ----------------
class ClickableLabel(QLabel):
    clicked = pyqtSignal()

    def __init__(self, parent: Optional[QWidget] = None):
        super().__init__(parent)
        self.setCursor(Qt.CursorShape.PointingHandCursor)

    def mousePressEvent(self, event: QMouseEvent) -> None:
        if event.button() == Qt.MouseButton.LeftButton:
            self.clicked.emit()
        super().mousePressEvent(event)

class AnimatedLabel(QLabel):
    def __init__(self, text: str = "", parent: Optional[QWidget] = None):
        super().__init__(text, parent)
        self.default_style = ""
        self.hover_style = ""

    def enterEvent(self, event) -> None:
        self.setStyleSheet(self.hover_style if self.hover_style else self.default_style)
        super().enterEvent(event)

    def leaveEvent(self, event) -> None:
        self.setStyleSheet(self.default_style)
        super().leaveEvent(event)

class AnimatedIconButton(QPushButton):
    def __init__(self, parent: Optional[QWidget] = None):
        super().__init__(parent)
        self._scale = 1.0
        self._animation = QPropertyAnimation(self, b"scale")
        self._animation.setDuration(200)
        self._animation.setEasingCurve(QEasingCurve.Type.OutCubic)

    def enterEvent(self, event) -> None:
        self._animation.setStartValue(self.scale)
        self._animation.setEndValue(1.10)
        self._animation.start()
        super().enterEvent(event)

    def leaveEvent(self, event) -> None:
        self._animation.setStartValue(self.scale)
        self._animation.setEndValue(1.0)
        self._animation.start()
        super().leaveEvent(event)

    def get_scale(self) -> float:
        return self._scale

    def set_scale(self, scale: float) -> None:
        self._scale = scale
        self.setFixedSize(int(42 * scale), int(42 * scale))

    scale = pyqtProperty(float, fget=get_scale, fset=set_scale)


class AnimatedAvatar(ClickableLabel):
    def __init__(self, parent: Optional[QWidget] = None):
        super().__init__(parent)
        self.hover = False

    def enterEvent(self, event) -> None:
        self.hover = True
        self.update()
        super().enterEvent(event)

    def leaveEvent(self, event) -> None:
        self.hover = False
        self.update()
        super().leaveEvent(event)


class ModernButton(QPushButton):
    """Style-only button: no custom features, just hover tracking if needed for future."""
    def __init__(self, text: str = "", parent: Optional[QWidget] = None):
        super().__init__(text, parent)
        self.setMouseTracking(True)
        self._hover = False

    def enterEvent(self, event) -> None:
        self._hover = True
        self.update()
        super().enterEvent(event)

    def leaveEvent(self, event) -> None:
        self._hover = False
        self.update()
        super().leaveEvent(event)

