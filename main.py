# -*- coding: utf-8 -*-
"""
Created on Sun Oct 11 11:13:15 2026

@author: evans
"""

import sys
from PyQt5.QtWidgets import QApplication

from mainWindowClass import MainWindow

app = QApplication(sys.argv)
w = MainWindow()
w.show()
app.exec()