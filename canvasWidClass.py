# -*- coding: utf-8 -*-
"""
Created on Sun Oct  4 16:51:40 2026

@author: evans
"""

import random
import numpy as np

from PyQt5.QtCore import Qt, pyqtProperty, QSize
from PyQt5.QtGui import QPainter, QPixmap, QTransform, QColor
from PyQt5.QtWidgets import (
    QWidget,
)

class AnimatedPixmap(QWidget):
    def __init__(self, parent, scale):
        super().__init__(parent)
        self.scale = scale
        self.frames = []
        self._x = 0.0
        self._y = 0.0
        self._r = 0.0
        self._s = 1.0
        
    def addFrame(self, imageFile):
        pm = QPixmap(imageFile)
        w = int(self.scale*pm.width())
        h = int(self.scale*pm.height())
        self.frames.append(pm.scaled(w, h, transformMode=Qt.TransformationMode.SmoothTransformation))
        
    def sizeHint(self):
        return QSize(self.frames[0].width(), self.frames[0].height())
        
    def get_x(self):
        return self._x
        
    def set_x(self, value):
        self._x = value
        self.parent().update()
        
    x = pyqtProperty(float, fget=get_x, fset=set_x)
    
    def get_y(self):
        return self._y
        
    def set_y(self, value):
        self._y = value
        self.parent().update()
        
    y = pyqtProperty(float, fget=get_y, fset=set_y)
    
    def get_r(self):
        return self._r
        
    def set_r(self, value):
        self._r = value
        self.parent().update()
        
    r = pyqtProperty(float, fget=get_r, fset=set_r)
    
    def get_stretch(self):
        return self._s
    
    def set_stretch(self, stretch):
        self._s = stretch
        self.parent().update()
        
    s = pyqtProperty(float, fget=get_stretch, fset=set_stretch)
    
    def get_can_pos(self, e_cent, ppkm):
        tmat = ppkm*np.array([[0.0, 1.0],
                             [-1.0, 0.0]])
        sp_crd = np.array([self._x, self._y])
        ccpos = np.matmul(tmat, sp_crd) + e_cent
        w = self.frames[0].width()*self._s
        h = self.frames[0].height()*self._s
        corners = np.array([[0.0, w,  w, 0.0],
                            [0.0, 0.0, h, h]])
        rad = 0.0174533*self._r
        sn = np.sin(rad)
        cs = np.cos(rad)
        rmat = np.array([[cs, -sn],
                         [sn, cs]])
        r_corn = np.matmul(rmat, corners)
        r_cent = 0.25*np.matmul(r_corn,np.ones(4, dtype=float))
        minx = np.min(r_corn[0,:])
        miny = np.min(r_corn[1,:])
        shft_cent = r_cent - np.array([minx, miny])
        
        posf = ccpos - shft_cent
        return [int(posf[0]), int(posf[1])]
        

class CanvasWid(QWidget):
    def __init__(self, parent, width, height):
        #print('calling canvas const...')
        super().__init__(parent)
        
        self._w = width
        self._h = height
        
        self.bg = AnimatedPixmap(self, 0.8)
        self.bg.addFrame('C:/ProgramResources/AsteroidDefender/images/background/background.png')
        
        self.ast = AnimatedPixmap(self, 0.1)
        for i in range(0, 4):
            self.ast.addFrame(f"C:/ProgramResources/AsteroidDefender/images/asteroid/asteroid{i}.png")
            
        self.ast_ar = AnimatedPixmap(self, 0.4)
        self.ast_ar.addFrame("C:/ProgramResources/AsteroidDefender/images/arrows/yellow_arrow0.png")
        
        self.mis = AnimatedPixmap(self, 0.15)
        for i in range(0, 4):
            self.mis.addFrame(f"C:/ProgramResources/AsteroidDefender/images/missile/missile{i}.png")
            
        self.mis_ar = AnimatedPixmap(self, 0.4)
        self.mis_ar.addFrame("C:/ProgramResources/AsteroidDefender/images/arrows/green_arrow0.png")
            
        self.exp = AnimatedPixmap(self, 0.1)
        for i in range(0, 3):
            self.exp.addFrame(f"C:/ProgramResources/AsteroidDefender/images/explosion/explosion{i}.png")
        
        
        self.ast_dashes = list()
        self.mis_dashes = list()
        
        self._state = 0 # 0: pending user data, 1: running simulation, 2: missile impact, 3: earth impact
        self._totfrm = 0
        self._cycfrm = 0
        self._rnd_hi_scr = 0

        self.frame_ast_x = list()
        self.frame_ast_r = list()
        self.frame_mis_x = list()
        self.frame_mis_r = list()
        
        bw = self.bg.frames[0].width()
        bh = self.bg.frames[0].height()
        self.can_crd_earth = np.array([0.494*bw, 0.493*bh])
        self.pixperkm = 0.01305*0.8 ## (times scale of bg image)
        self.lnchpad = np.array([4000.0, 0.0])  ## launch pad coordinates in space
        self.mislen = self.mis.frames[0].height()/self.pixperkm ## missile image length in km
        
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

    def get_st(self):
        return self._state
        
    def set_st(self, value):
        self._state = int(value)
        self.update()
        
    st = pyqtProperty(int, fget=get_st, fset=set_st)

    def get_fm(self):
        return self._totfrm
        
    def set_fm(self, value):
        self._totfrm = int(value)
        self.update()
        
    fm = pyqtProperty(int, fget=get_fm, fset=set_fm)

    def sizeHint(self):
        return QSize(self.bg.frames[0].width(), self.bg.frames[0].height())

    def getHitComment(self):
        comLst = ["Direct Hit! ",
                  "Nice! ",
                  "What asteroid?  Where? ",
                  "You're the boss! ",
                  "Nice aimin' Captain Kirk! "]
        return comLst[random.randint(0, len(comLst) - 1)]

    def getMissComment(self):
        comLst = ["Nothin but space! ",
                  "Where ya shootin? ",
                  "Whiff! ",
                  "Missed, we're all dead ",
                  "I'd run that calculation again ",
                  "You couldn't hit a methane cloud if you fell off Saturn's rings! "]
        return comLst[random.randint(0, len(comLst) - 1)]
        
    def paintEvent(self, e):
        painter = QPainter(self)
        
        #rect = QRect(0, 0, 500, 500)
        painter.drawPixmap(0, 0, self.bg.frames[0])

        pen = painter.pen()
        pen.setColor(QColor("white"))
        painter.setPen(pen)
        
        font = painter.font()
        font.setFamily("Times")
        font.setPointSize(16)
        painter.setFont(font)
        
        tmat = self.pixperkm*np.array([[0.0, 1.0],
                             [-1.0, 0.0]])
        
        if self._state == 0:
            ## Corner text
            
            tr = self.parent().tries_left
            painter.drawText(20, 20, f"tries remaining: {tr}")
            
            ## Missile arrow
            self.mis_ar.set_x(self.mis.get_x())
            self.mis_ar.set_y(self.mis.get_y())
            self.mis_ar.set_r(self.mis.get_r())
            pos = self.mis_ar.get_can_pos(self.can_crd_earth, self.pixperkm)
            # tns = QTransform()
            # st = self.mis_ar.get_stretch()
            # tns.scale(1.0, st)
            # tns.rotate(self.mis_ar.get_r())
            st = self.mis_ar.get_stretch()
            tns = QTransform().scale(st, st)
            st_ar = self.mis_ar.frames[0].transformed(tns, Qt.TransformationMode.SmoothTransformation)
            tns = QTransform().rotate(self.mis_ar.get_r())
            rot_ar = st_ar.transformed(tns, Qt.TransformationMode.SmoothTransformation)
            painter.drawPixmap(pos[0], pos[1], rot_ar)
            
            ## Missile
            pos = self.mis.get_can_pos(self.can_crd_earth, self.pixperkm)
            tns = QTransform().rotate(self.mis.get_r())
            rot_mis = self.mis.frames[0].transformed(tns, Qt.TransformationMode.SmoothTransformation)
            painter.drawPixmap(pos[0], pos[1], rot_mis)
            
            ## Asteroid arrow
            self.ast_ar.set_x(self.ast.get_x())
            self.ast_ar.set_y(self.ast.get_y())
            pos = self.ast_ar.get_can_pos(self.can_crd_earth, self.pixperkm)
            # tns = QTransform()
            # st = self.ast_ar.get_stretch()
            # tns.scale(1.0, st)
            # tns.rotate(self.ast_ar.get_r())
            st = self.ast_ar.get_stretch()
            tns = QTransform().scale(st, st)
            st_ar = self.ast_ar.frames[0].transformed(tns, Qt.TransformationMode.SmoothTransformation)
            tns = QTransform().rotate(self.ast_ar.get_r())
            rot_ar = st_ar.transformed(tns, Qt.TransformationMode.SmoothTransformation)
            painter.drawPixmap(pos[0], pos[1], rot_ar)
            
            ## Asteroid
            pos = self.ast.get_can_pos(self.can_crd_earth, self.pixperkm)
            tns = QTransform().rotate(self.ast.get_r())
            rot_ast = self.ast.frames[0].transformed(tns, Qt.TransformationMode.SmoothTransformation)
            painter.drawPixmap(pos[0], pos[1], rot_ast)
        elif self._state == 1:
            ## Missile dashes
            pen = painter.pen()
            pen.setColor(QColor("green"))
            pen.setWidth(3)
            painter.setPen(pen)
            
            for d in self.mis_dashes:
                if d[2] <= self._totfrm:
                    st = np.matmul(tmat, d[0]) + self.can_crd_earth
                    end = np.matmul(tmat, d[1]) + self.can_crd_earth
                    painter.drawLine(int(st[0]), int(st[1]), int(end[0]), int(end[1]))
                    
            ## Asteroid dashes
            pen = painter.pen()
            pen.setColor(QColor("yellow"))
            painter.setPen(pen)
            
            for d in self.ast_dashes:
                if d[2] <= self._totfrm:
                    st = np.matmul(tmat, d[0]) + self.can_crd_earth
                    end = np.matmul(tmat, d[1]) + self.can_crd_earth
                    painter.drawLine(int(st[0]), int(st[1]), int(end[0]), int(end[1]))
            
            ## Missile
            tf = self._totfrm
            self.mis.set_x(self.frame_mis_x[tf][0])
            self.mis.set_y(self.frame_mis_x[tf][1])
            self.mis.set_r(self.frame_mis_r[tf])
            pos = self.mis.get_can_pos(self.can_crd_earth, self.pixperkm)
            tns = QTransform().rotate(self.mis.get_r())
            cf = int(np.mod(self._totfrm,4))
            if cf == 0:
                fm = 1 
            elif cf == 1 or cf == 3:
                fm = 2 
            elif cf == 2:
                fm = 3
            rot_mis = self.mis.frames[fm].transformed(tns, Qt.TransformationMode.SmoothTransformation)
            painter.drawPixmap(pos[0], pos[1], rot_mis)
            
            ## Asteroid
            self.ast.set_x(self.frame_ast_x[tf][0])
            self.ast.set_y(self.frame_ast_x[tf][1])
            self.ast.set_r(self.frame_ast_r[tf])
            pos = self.ast.get_can_pos(self.can_crd_earth, self.pixperkm)
            tns = QTransform().rotate(self.ast.get_r())
            rot_ast = self.ast.frames[0].transformed(tns, Qt.TransformationMode.SmoothTransformation)
            painter.drawPixmap(pos[0], pos[1], rot_ast)
        elif self._state == 2 or self._state == 4:
            ## Missile dashes
            pen = painter.pen()
            pen.setColor(QColor("green"))
            pen.setWidth(3)
            painter.setPen(pen)
            
            for d in self.mis_dashes:
                st = np.matmul(tmat, d[0]) + self.can_crd_earth
                end = np.matmul(tmat, d[1]) + self.can_crd_earth
                painter.drawLine(int(st[0]), int(st[1]), int(end[0]), int(end[1]))
                    
            ## Asteroid dashes
            pen = painter.pen()
            pen.setColor(QColor("yellow"))
            painter.setPen(pen)
            
            for d in self.ast_dashes:
                st = np.matmul(tmat, d[0]) + self.can_crd_earth
                end = np.matmul(tmat, d[1]) + self.can_crd_earth
                painter.drawLine(int(st[0]), int(st[1]), int(end[0]), int(end[1]))
            
            ## Explosion
            self.exp.set_x(self.mis.get_x())
            self.exp.set_y(self.mis.get_y())
            pos = self.exp.get_can_pos(self.can_crd_earth, self.pixperkm)
            if self._totfrm < 2:
                fm = 0 
            elif self._totfrm < 4:
                fm = 1 
            else:
                fm = 2 
            painter.drawPixmap(pos[0], pos[1], self.exp.frames[fm])
            
            ## Asteroid
            pos = self.ast.get_can_pos(self.can_crd_earth, self.pixperkm)
            tns = QTransform().rotate(self.ast.get_r())
            if self._state == 2:
                fm += 1
            else:
                fm = 0
            rot_ast = self.ast.frames[fm].transformed(tns, Qt.TransformationMode.SmoothTransformation)
            painter.drawPixmap(pos[0], pos[1], rot_ast)

            ## Display
            pen = painter.pen()
            pen.setColor(QColor("white"))
            painter.setPen(pen)
            
            if self._totfrm > 10:
                if self._totfrm == 11:
                    if self._state == 2:
                        self.com = self.getHitComment()
                    else:
                        self.com = self.getMissComment()
                mispos = np.array([self.mis.get_x(), self.mis.get_y()])
                misdist = np.linalg.norm(mispos)
                tl = self.parent().tries_left
                if self._state == 2:
                    score = int(misdist + 1000*tl)
                else:
                    score = 0
                painter.drawText(20, 20, f"{self.com} Score: {score}")
                if score > self._rnd_hi_scr:
                    self._rnd_hi_scr = score
                if tl == 1:
                    painter.drawText(20, 50, f"Round high score: {self._rnd_hi_scr}  Thanks for playing!")
        else:
            ## Missile dashes
            pen = painter.pen()
            pen.setColor(QColor("green"))
            pen.setWidth(3)
            painter.setPen(pen)
            
            for d in self.mis_dashes:
                st = np.matmul(tmat, d[0]) + self.can_crd_earth
                end = np.matmul(tmat, d[1]) + self.can_crd_earth
                painter.drawLine(int(st[0]), int(st[1]), int(end[0]), int(end[1]))
                    
            ## Asteroid dashes
            pen = painter.pen()
            pen.setColor(QColor("yellow"))
            painter.setPen(pen)
            
            for d in self.ast_dashes:
                st = np.matmul(tmat, d[0]) + self.can_crd_earth
                end = np.matmul(tmat, d[1]) + self.can_crd_earth
                painter.drawLine(int(st[0]), int(st[1]), int(end[0]), int(end[1]))            
            
            ## Missile
            pos = self.mis.get_can_pos(self.can_crd_earth, self.pixperkm)
            tns = QTransform().rotate(self.mis.get_r())
            cf = int(np.mod(self._totfrm,4))
            if cf == 0:
                fm = 1 
            elif cf == 1 or cf == 3:
                fm = 2 
            elif cf == 2:
                fm = 3
            rot_mis = self.mis.frames[fm].transformed(tns, Qt.TransformationMode.SmoothTransformation)
            painter.drawPixmap(pos[0], pos[1], rot_mis)
            
            ## Explosion
            self.exp.set_x(self.ast.get_x())
            self.exp.set_y(self.ast.get_y())
            pos = self.exp.get_can_pos(self.can_crd_earth, self.pixperkm)
            if self._totfrm < 2:
                fm = 0 
            elif self._totfrm < 4:
                fm = 1 
            else:
                fm = 2
            painter.drawPixmap(pos[0], pos[1], self.exp.frames[fm])

            ## Display
            pen = painter.pen()
            pen.setColor(QColor("white"))
            painter.setPen(pen)
            
            if self._totfrm > 10:
                if self._totfrm == 11:
                    self.com = self.getMissComment()
                tl = self.parent().tries_left
                painter.drawText(20, 20, f"{self.com} Score: 0")
                if tl == 1:
                    painter.drawText(20, 50, f"Round high score: {self._rnd_hi_scr}   Thanks for playing!")
                    
            
        
        painter.end()
        
    def _trigger_refresh(self):
        #print('calling _trigger_refresh')
        self.update()