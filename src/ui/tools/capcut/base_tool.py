from PyQt6 import QtWidgets, QtCore
from domain.project_state import ProjectState

class CapcutBaseTool(QtWidgets.QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.state = ProjectState()
        
        # Main layout
        main_layout = QtWidgets.QVBoxLayout(self)
        main_layout.setContentsMargins(10, 10, 10, 10)
        main_layout.setSpacing(10)
        
        # Title
        title = QtWidgets.QLabel("Công Cụ CapCut")
        title.setStyleSheet("font-size: 18px; font-weight: bold; margin-bottom: 10px;")
        main_layout.addWidget(title)
        
        # Description
        desc = QtWidgets.QLabel("Công cụ CapCut")
        desc.setStyleSheet("color: #666; margin-bottom: 20px;")
        main_layout.addWidget(desc)
        
        # Tab widget
        self.tabs = QtWidgets.QTabWidget()
        self.tabs.setTabPosition(QtWidgets.QTabWidget.TabPosition.North)
        self.tabs.setDocumentMode(True)
        main_layout.addWidget(self.tabs, 1)