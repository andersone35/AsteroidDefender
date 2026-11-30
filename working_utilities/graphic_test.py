# -*- coding: utf-8 -*-
"""
Spyder Editor

This is a temporary script file.
"""
import sys
import time

from PyQt6.QtCore import Qt, QPropertyAnimation, pyqtProperty, QParallelAnimationGroup, QPoint, QObject, QSize, QRect
from PyQt6.QtGui import QBrush, QPainter, QPen, QPixmap, QImage, QTransform
from PyQt6.QtWidgets import (
    QApplication,
    QGraphicsEllipseItem,
    QGraphicsItem,
    QGraphicsPixmapItem,
    QGraphicsRectItem,
    QGraphicsScene,
    QGraphicsView,
    QHBoxLayout,
    QPushButton,
    QSlider,
    QVBoxLayout,
    QWidget,
)

class CanvasWid(QWidget):
    def __init__(self, *args, **kwargs):
        #print('calling canvas const...')
        super().__init__(*args, **kwargs)
        
        self.bg = QPixmap("images/background/background.png").scaled(700,700)
        self.ast = QPixmap("images/asteroid/asteroid.png").scaled(70, 70)
        #self.ast = QPixmap("images/test_image.png").scaled(70, 70)
        
        self._ast_x = 0
        self.ast_y = 0
        self.ast_r = 0.0
        
        ## Use .scaled() to resize
        
        ## To rotate:
        
        # from PyQt6.QtCore import Qt
        # from PyQt6.QtGui import QPixmap, QTransform
        
        # # Load your original pixmap
        # pixmap = QPixmap("image.png")
        
        # # Create a transform and rotate it by 45 degrees
        # transform = QTransform().rotate(45)
        
        # # Apply the transformation with smooth smoothing (optional)
        # rotated_pixmap = pixmap.transformed(transform, Qt.TransformationMode.SmoothTransformation)

        
    def sizeHint(self):
        return QSize(700, 700)
    
    def getAst_x(self):
        print('calling getAst_x')
        return self._ast_x
        
    def setAst_x(self, value):
        print('calling setAst_x' + str(value))
        self._ast_x = value
        self.update()
        
    ast_x = pyqtProperty(int, fget=getAst_x, fset=setAst_x)
        
    def paintEvent(self, e):
        print('calling paintEvent...')
        painter = QPainter(self)
        
        #rect = QRect(0, 0, 500, 500)
        painter.drawPixmap(0, 0, self.bg)
        
        ax = self._ast_x
        ay = self.ast_y
        ar = self.ast_r
        
        tns = QTransform().rotate(ar)
        rot_ast = self.ast.transformed(tns, Qt.TransformationMode.SmoothTransformation)
        
        #rect2 = QRect(ax, ay, 50, 50)
        painter.drawPixmap(ax, ay, rot_ast) 
        
        painter.end()
        
    def _trigger_refresh(self):
        #print('calling _trigger_refresh')
        self.update()

class Window(QWidget):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        
        # self.scene = QGraphicsScene(0, 0, 500, 500)
        
        # bkit = self.scene.addPixmap(QPixmap("images/background/background.png"))
        # bkit.setPos(0, 0)
        # bkit.setScale(0.5)
        
        # self.astrd = QPixmap("images/asteroid/asteroid.png")
        # self.astrd_it = self.scene.addPixmap(QPixmap("images/asteroid/asteroid.png"))
        # self.astrd_it.setPos(100, 100)
        # self.astrd_it.setScale(0.1)
        
        # self.view = QGraphicsView(self.scene)
        # self.view.setRenderHint(QPainter.RenderHint.Antialiasing)
        
        vbox = QVBoxLayout()
        
        self.canvas = CanvasWid()
        vbox.addWidget(self.canvas)
        
        self.adv = QPushButton("Advance")
        self.adv.clicked.connect(self.advance)
        vbox.addWidget(self.adv)
        
        self.rot = QPushButton("Rotate")
        self.rot.clicked.connect(self.rotate)
        vbox.addWidget(self.rot)
        
        # self.adv_all = QPushButton("Advance All")
        # self.adv_all.clicked.connect(self.advance_all)
        # vbox.addWidget(self.adv_all)
        
        self.setLayout(vbox)
        
        #self.canvas._trigger_refresh()
        
    def advance(self):
        self.anim = QPropertyAnimation(self.canvas, b"ast_x")
        self.anim.setStartValue(0)
        self.anim.setEndValue(200)
        self.anim.setDuration(1500)
        self.anim_group = QParallelAnimationGroup()
        self.anim_group.addAnimation(self.anim)
        self.anim_group.start()
        
        # for i in range(0, 10):
        #     self.ast_x += 10
        #     self.ast_y += 10
        #     self.canvas._trigger_refresh()
        #     time.sleep(0.5)
    
    def rotate(self):
        for i in range(0, 10):
            self.canvas.ast_r += 15
            self.canvas._trigger_refresh()
            time.sleep(0.5)

app = QApplication(sys.argv)
w = Window()
w.show()
app.exec()



# scene = QGraphicsScene(0, 0, 500, 500)

# pixmap = QPixmap("images/background/background.png")
# pixmapitem = scene.addPixmap(pixmap)
# pixmapitem.setPos(0, 0)
# pixmapitem.setScale(0.5)

# astpm = QPixmap("images/asteroid/asteroid.png")
# astpmitem = scene.addPixmap(astpm)
# astpmitem.setPos(100, 100)
# astpmitem.setScale(0.1)
# astpmitem.setFlag(QGraphicsItem.GraphicsItemFlag.ItemIsMovable)
# #pixmapitem.setRotation(45.0)

# view = QGraphicsView(scene)
# view.setRenderHint(QPainter.RenderHint.Antialiasing)
# view.setViewportUpdateMode(QGraphicsView.ViewportUpdateMode.FullViewportUpdate)
# view.show()

# # for i in range(0, 20):
# #     time.sleep(2.0)
# #     x = 100 + i*10
# #     y = 100 + i*10
# #     astpmitem.setPos(x, y)
# time.sleep(5.0)
# astpmitem.moveBy(50, 50)

# time.sleep(5.0)
# astpmitem.moveBy(50, 50)

# app.exec()

# # my_item.update()
# # scene.update()
# # view.viewport().update()