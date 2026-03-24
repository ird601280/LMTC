from PyQt5.QtCore import Qt
from PyQt5.QtGui import QIcon
from PyQt5.QtGui import QPixmap
from PyQt5.QtGui import QFont
from PyQt5.QtWidgets import QApplication, QMainWindow

import sys

def main():
    app = QApplication(sys.argv)
    window = QMainWindow()
    window.setWindowTitle("LMTC-EQUIP-IITD")
    window.setWindowIcon(QIcon("iitdelhilogo.ico"))
    window.setGeometry(10, 100, 1300, 700)
    window.show()
    sys.exit(app.exec_())

main()