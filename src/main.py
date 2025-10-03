import sys
import os
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from PyQt6.QtWidgets import QApplication
from PyQt6.QtGui import QFont
from PyQt6.QtCore import QTranslator, QLocale

from app.app import MainWindow
from app.startup import Startup
from app.config import config

def main():

    app = QApplication(sys.argv)
    
    startup = Startup()
    if not startup.initialize():
        print("Khởi tạo ứng dụng thất bại!")
        return 1
    
    app.setFont(QFont("Segoe UI", 10))
    
    translator = QTranslator()
    locale = QLocale.system().name()
    
    translation_path = config.BASE_DIR / "locales" / "translations" / f"app_{locale}.qm"
    if translation_path.exists():
        translator.load(str(translation_path))
        app.installTranslator(translator)

    window = MainWindow()
    window.show()
    
    return app.exec()

if __name__ == "__main__":
    sys.exit(main())
    