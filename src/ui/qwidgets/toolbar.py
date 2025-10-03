from PyQt6 import QtWidgets, QtGui, QtCore

class MainToolbar(QtWidgets.QToolBar):
    def __init__(self, assets_dir, settings, on_open_settings, on_toggle_theme, parent=None):
        super().__init__("MainToolbar", parent)
        self.assets_dir = assets_dir
        self.settings = settings
        self.on_open_settings = on_open_settings
        self.on_toggle_theme = on_toggle_theme
        self.setIconSize(QtCore.QSize(24, 24))
        self.setMovable(False)

        # Settings button
        self.act_settings = QtGui.QAction(self._icon("settings.svg"), "Cài đặt", self)
        self.act_settings.triggered.connect(self.on_open_settings)
        self.addAction(self.act_settings)

        # Theme toggle
        self.act_theme = QtGui.QAction("Theme", self)
        self.act_theme.setCheckable(True)
        self.act_theme.setChecked(self.settings.get("ui/theme", "light") == "dark")
        self._update_theme_icon()
        self.act_theme.triggered.connect(self._toggle_theme)
        self.addAction(self.act_theme)

        # Add spacer
        self.addWidget(QtWidgets.QWidget())  # Spacer
        self.addSeparator()

        # Status label
        self.status_label = QtWidgets.QLabel("Sẵn sàng")
        self.status_label.setAlignment(QtCore.Qt.AlignmentFlag.AlignRight)
        self.addWidget(self.status_label)

    def _icon(self, name: str):
        ico = QtGui.QIcon(str(self.assets_dir / name))
        if ico.isNull():
            return self.style().standardIcon(QtWidgets.QStyle.StandardPixmap.SP_FileIcon)
        return ico

    def _toggle_theme(self):
        self.on_toggle_theme(self.act_theme.isChecked())
        self._update_theme_icon()

    def _update_theme_icon(self):
        if self.settings.get("ui/theme", "light") == "dark":
            self.act_theme.setIcon(self._icon("theme-dark.svg"))
            self.act_theme.setText("Dark Mode")
        else:
            self.act_theme.setIcon(self._icon("theme-light.svg"))
            self.act_theme.setText("Light Mode")

    def set_status(self, message: str):
        self.status_label.setText(message)