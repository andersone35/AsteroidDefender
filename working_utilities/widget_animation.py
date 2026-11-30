# -*- coding: utf-8 -*-
"""
Created on Fri Oct  2 09:30:25 2026

@author: evans
"""

import sys

from PyQt6.QtCore import QPropertyAnimation, QParallelAnimationGroup, QPoint, QPointF
from PyQt6.QtWidgets import (
    QGraphicsScene, 
    QGraphicsView, 
    QGraphicsRectItem, 
    QApplication, 
    QWidget, 
    QGraphicsOpacityEffect, 
    QVBoxLayout,
    QPushButton
)
from PyQt6.QtGui import QBrush, QPen, QPainter
from PyQt6.QtCore import Qt

QPainter.draw

class rectWid(QWidget):
    def __init__(self, parent):
        super().__init__(parent)
        self.rect = QGraphicsRectItem(0, 0, 100, 100)
    
    def setProperty(self, name, value):
        if name == "pos" or name == b"pos":
            return self.rect.setPos(value)
        else:
            return super().setProperty(name, value)
            
    def property(self, name):
        if name == "pos" or name == b"pos":
            return self.rect.pos()
        else:
            return super().property(name)
        
    def show(self):
        self.rect.show()

class Window(QWidget):
    def __init__(self):
        super().__init__()
        
        self.resize(500,500)
        rect = rectWid(self)
        rect.setProperty("pos", QPointF(200, 200))
        brush = QBrush(Qt.GlobalColor.red)
        rect.rect.setBrush(brush)
        
        
        anim = QPropertyAnimation(rect, b"pos")
        anim.setEndValue(QPoint(300,300))
        anim.setDuration(2000)
        self.anim_group = QParallelAnimationGroup()
        self.anim_group.addAnimation(anim)
        self.anim_group.start()
        
        # self.resize(600, 600)
        # self.child = QWidget(self)
        # effect = QGraphicsOpacityEffect(self.child)
        # self.child.setGraphicsEffect(effect)
        # self.child.setStyleSheet("background-color:red;border-radius:15px;")
        # self.child.resize(100, 100)
        # self.anim = QPropertyAnimation(self.child, b"pos")
        # self.anim.setEndValue(QPoint(200, 200))
        # self.anim.setDuration(1500)
        # self.anim_2 = QPropertyAnimation(effect, b"opacity")
        # self.anim_2.setStartValue(0)
        # self.anim_2.setEndValue(1)
        # self.anim_2.setDuration(2500)
        # self.anim_group = QParallelAnimationGroup()
        # self.anim_group.addAnimation(self.anim)
        # self.anim_group.addAnimation(self.anim_2)
        # self.anim_group.start()
    
    def advance(self):
        self.anim_group.start()
        
app = QApplication(sys.argv)
w = Window()
w.show()
app.exec()