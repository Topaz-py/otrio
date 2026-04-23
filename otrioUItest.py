import sys

from PyQt6.QtGui import QGuiApplication
from PyQt6.QtQml import QQmlApplicationEngine


app = QGuiApplication(sys.argv)

engine = QQmlApplicationEngine()
engine.quit.connect(app.quit)
engine.load('otrioUI\otrioUIContent\otrioScreen.ui.qml')
if not engine.rootObjects():
    sys.exit(-1)

sys.exit(app.exec())