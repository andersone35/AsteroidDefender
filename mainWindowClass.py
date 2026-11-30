# -*- coding: utf-8 -*-
"""
Created on Thu Oct  8 21:02:01 2026

@author: evans
"""

import numpy as np
import random
from datetime import datetime

from PyQt5.QtCore import (Qt, 
                          QPropertyAnimation, 
                          QParallelAnimationGroup, 
                          QSequentialAnimationGroup,
                          QUrl,
                          QTimer)

from PyQt5.QtMultimedia import (QMediaPlayer,
                                QMediaContent,
                                QMediaPlaylist,
                                QSoundEffect)

from PyQt5.QtGui import QPixmap

from PyQt5.QtWidgets import (
    QWidget,
    QHBoxLayout,
    QVBoxLayout,
    QGridLayout,
    QLabel,
    QLineEdit,
    QDial,
    QPushButton,
)

from canvasWidClass import CanvasWid
from hiScoreUtil import PasswordBox, HiScoreBox

def full_atan(vec):
    if vec[0] > 0:
        return np.arctan(vec[1]/vec[0])
    elif vec[0] < 0:
        return np.arctan(vec[1]/vec[0]) + 3.14159
    else:
        vx = 1e-6*np.abs(vec[1])
        return np.arctan(vec[1]/vx)

class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        
        hbox1 = QHBoxLayout()
        
        vbox1 = QVBoxLayout()
        
        #vbox1.setHorizontalSizeConstraint(QLayout.SizeConstraint.SetMaximumSize)
        
        #-----------------------------------------
        instr = ["Fire the Owl-liminator to intercept the asteroid and save the world.  ", 
                "Set the thrust and angle on the dials below, then click the button to launch.  ",
                "Each player gets 3 tries.  The quicker you hit the asteroid, the higher your score!  ",
                "Remember:"]
        instLabel = QLabel(''.join(instr))
        instLabel.setWordWrap(True)
        instLabel.setFixedWidth(300)
        vbox1.addWidget(instLabel)
        #----------------------------------------
        
        formulas = QLabel()
        formulas.setPixmap(QPixmap("C:/ProgramResources/AsteroidDefender/images/formulas.png"))
        vbox1.addWidget(formulas)
        
        #----------------------------------------
        
        nameLabel = QLabel("Name:")
        nameLabel.setFixedHeight(20)
        nameLabel.setMaximumWidth(300)
        vbox1.addWidget(nameLabel)
        
        self.nameField = QLineEdit()
        self.nameField.setFixedHeight(30)
        self.nameField.setMaximumWidth(300)
        self.nameField.setPlaceholderText(" ")
        vbox1.addWidget(self.nameField)
        
        #-----------------------------------------
        
        hbox2 = QHBoxLayout()
        self.thrustDisplay = QLabel("10 %")
        self.thrustDisplay.setFixedHeight(20)
        self.thrustDisplay.setMaximumWidth(150)
        self.thrustDisplay.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        hbox2.addWidget(self.thrustDisplay)
        
        self.angleDisplay = QLabel("0 degrees")
        self.angleDisplay.setFixedHeight(20)
        self.angleDisplay.setMaximumWidth(150)
        self.angleDisplay.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        hbox2.addWidget(self.angleDisplay)
        
        vbox1.addLayout(hbox2)
        
        #------------------------------------------
        
        hbox3 = QHBoxLayout()
        self.thrustDial = QDial()
        self.thrustDial.valueChanged.connect(self.update_thrust)
        self.thrustDial.setFixedHeight(100)
        self.thrustDial.setMaximumWidth(150)
        self.thrustDial.setRange(10,100)
        self.thrustDial.setSingleStep(1)
        hbox3.addWidget(self.thrustDial)
        
        self.angleDial = QDial()
        self.angleDial.valueChanged.connect(self.update_angle)
        self.angleDial.setFixedHeight(100)
        self.angleDial.setMaximumWidth(150)
        self.angleDial.setRange(-60, 60)
        self.angleDial.setSingleStep(1)
        hbox3.addWidget(self.angleDial)
        
        vbox1.addLayout(hbox3)
        
        #--------------------------------------------
        
        hbox4 = QHBoxLayout()
        self.thrustLabel = QLabel("Thrust")
        self.thrustLabel.setFixedHeight(20)
        self.thrustLabel.setMaximumWidth(150)
        self.thrustLabel.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        hbox4.addWidget(self.thrustLabel)
        
        self.angleLabel = QLabel("Angle")
        self.angleLabel.setFixedHeight(20)
        self.angleLabel.setMaximumWidth(150)
        self.angleLabel.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        hbox4.addWidget(self.angleLabel)
        
        vbox1.addLayout(hbox4)
        
        # --------------------------------------------
        
        hbox5 = QHBoxLayout()
        self.launchButton = QPushButton("Launch")
        self.launchButton.setMaximumWidth(150)
        self.launchButton.clicked.connect(self.launch_missile)
        hbox5.addWidget(self.launchButton)
        
        self.resetButton = QPushButton("Reset")
        self.resetButton.setMaximumWidth(150)
        self.resetButton.clicked.connect(self.user_reset)
        hbox5.addWidget(self.resetButton)
        
        vbox1.addLayout(hbox5)
        # -------------------------------------------------
        
        spacer = QLabel("")
        spacer.setMaximumWidth(300)
        vbox1.addWidget(spacer)
        
        hbox1.addLayout(vbox1)
        
        # ------------------------------------------------
        
        self.canvas = CanvasWid(self, 800, 800)
        hbox1.addWidget(self.canvas)
        
        # ------------------------------------------------
        
        hbox1.addWidget(QLabel(""))
        
        # ------------------------------------------------
        
        vbox2 = QVBoxLayout()
        hsTitle = QLabel("High Scores")
        hfont = hsTitle.font()
        hfont.setPointSize(16)
        hsTitle.setFont(hfont)
        hsTitle.setFixedHeight(30)
        hsTitle.setMaximumWidth(300)
        hsTitle.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        vbox2.addWidget(hsTitle)
        
        self.hsGrid = QGridLayout()
        hfont.setPointSize(14)
        name = QLabel("Name")
        name.setFont(hfont)
        name.setFixedHeight(30)
        name.setMaximumWidth(150)
        self.hsGrid.addWidget(name, 0, 0)
        score = QLabel("Score")
        score.setFont(hfont)
        score.setFixedHeight(30)
        score.setMaximumWidth(75)
        self.hsGrid.addWidget(score, 0, 1)
        date = QLabel("Date")
        date.setFont(hfont)
        date.setFixedHeight(30)
        date.setMaximumWidth(150)
        self.hsGrid.addWidget(date, 0, 2)

        for row in range(1, 11):
            for col in range(0, 3):
                lab = QLabel('--')
                lab.setFixedHeight(20)
                self.hsGrid.addWidget(lab, row, col)

        self.load_hi_scores()
        self.update_hi_scr_disp()
        
        vbox2.addLayout(self.hsGrid)
        
        # -------------------------------------------------
        
        manageButton = QPushButton("Manage High Scores")
        manageButton.clicked.connect(self.manage_clk)
        manageButton.setFixedHeight(30)
        manageButton.setMaximumWidth(300)
        vbox2.addWidget(manageButton)
        
        ogLogo = QLabel()
        ogLogo.setPixmap(QPixmap("C:/ProgramResources/AsteroidDefender/images/missile/OG_owl.png").scaled(300,200))
        vbox2.addWidget(ogLogo)
        
        #spacer2 = QLabel("")
        #spacer2.setMaximumWidth(300)
        
        hbox1.addLayout(vbox2)
        
        self.setLayout(hbox1)
        
        ## --- End layout definition ------------------------------------
        
        self.update_thrust()
        self.update_angle()
        
        self.ast_init_x = 35000.
        self.ast_init_y = 0. 
        self.ast_init_vx = 0. 
        self.ast_init_vy = 0.
        self.tries_left = 3
        
        self.reset_asteroid()

        ## create initial user pending animation
        
        self.usr_pend_anim = QSequentialAnimationGroup()
        
        step1grp = QParallelAnimationGroup()
        mis_anim = QPropertyAnimation(self.canvas.mis_ar, b"s")
        mis_anim.setStartValue(1.0)
        mis_anim.setEndValue(1.2)
        mis_anim.setDuration(500)
        step1grp.addAnimation(mis_anim)
        ast_anim = QPropertyAnimation(self.canvas.ast_ar, b"s")
        ast_anim.setStartValue(1.0)
        ast_anim.setEndValue(1.2)
        ast_anim.setDuration(500)
        step1grp.addAnimation(ast_anim)
        self.usr_pend_anim.addAnimation(step1grp)
        
        step2grp = QParallelAnimationGroup()
        mis_anim = QPropertyAnimation(self.canvas.mis_ar, b"s")
        mis_anim.setStartValue(1.2)
        mis_anim.setEndValue(1.0)
        mis_anim.setDuration(500)
        step2grp.addAnimation(mis_anim)
        ast_anim = QPropertyAnimation(self.canvas.ast_ar, b"s")
        ast_anim.setStartValue(1.2)
        ast_anim.setEndValue(1.0)
        ast_anim.setDuration(500)
        step2grp.addAnimation(ast_anim)
        
        self.usr_pend_anim.addAnimation(step2grp)
        
        self.usr_pend_anim.setLoopCount(-1)
        
        self.usr_pend_anim.start()
        
        # Create soundtrack utilities
        
        self.player = QMediaPlayer()
        self.playlist = QMediaPlaylist()
        self.playlist.setPlaybackMode(QMediaPlaylist.Loop)
        self.playlist.addMedia(QMediaContent(QUrl.fromLocalFile("C:/ProgramResources/AsteroidDefender/audio/asteroid_soundtrack.mp3")))
        # self.player.setMedia("audio/asteroid_soundtrack.mp3")
        # self.player.setMedia(QMediaContent(QUrl.fromLocalFile("audio/asteroid_soundtrack.mp3")))
        self.player.setPlaylist(self.playlist)
        self.player.setVolume(40)
        self.player.play()
        
        self.thrusterFX = QSoundEffect()
        self.thrusterFX.setSource(QUrl.fromLocalFile("C:/ProgramResources/AsteroidDefender/audio/thruster.wav"))
        self.thrusterFX.setLoopCount(QSoundEffect.Infinite)
        
        self.expFX = QSoundEffect()
        self.expFX.setSource(QUrl.fromLocalFile("C:/ProgramResources/AsteroidDefender/audio/explosion.wav"))
        
        # self.player = QMediaPlayer()
        # self.aud_out = QAudioOutput()
        # self.player.setAudioOutput(self.aud_out)
        
        # self.aud_out.setDevice(QMediaDevices().audioOutputs()[0])
        # self.aud_out.setVolume(0.4)
        
        # self.player.setSource("audio/asteroid_soundtrack.mp3")
        # self.player.play()
        
    def update_thrust(self):
        try:
            st = self.canvas._state
        except:
            return
        if st == 0:
            thval = int(self.thrustDial.value())
            self.thrustDisplay.setText(f"{thval} %")
        
        
    def update_angle(self):
        try:
            st = self.canvas._state
        except:
            return
        if st == 0:
            angle = self.angleDial.value()
            self.angleDisplay.setText(f"{angle} degrees")
            self.canvas.mis.set_r(float(angle))
            mlen = 0.3*self.canvas.mislen
            rad = 0.0174533*angle
            mx = self.canvas.lnchpad[0] + mlen*np.cos(rad)
            my = self.canvas.lnchpad[1] + mlen*np.sin(rad)
            self.canvas.mis.set_x(mx)
            self.canvas.mis.set_y(my)
            #self.canvas.update()
            
    def reset_asteroid(self):
        try:
            st = self.canvas._state
        except:
            return
        if st == 0:
            r_ang1 = 6.28319*random.random()
            ast_x = 6000.0*np.array([np.cos(r_ang1), np.sin(r_ang1)])
            r_ang2 = r_ang1 + 3.0*random.random() - 1.5
            #vmag = 12*(1 + random.random())  ## km per second, 10 needed to get to distance of 40000 km
            vmag = 12.5
            ast_v = vmag*np.array([np.cos(r_ang2), np.sin(r_ang2)])
            xmag = np.linalg.norm(ast_x)
            prevxmag = 0.9*xmag
            dt = 5
            coef = -352800  ## grav accel = coef*(1/xmag) 
            while xmag < 40000 and xmag > prevxmag:
                acc = (coef/(xmag*xmag*xmag))*ast_x
                vnext = ast_v + dt*acc
                xnext = ast_x + dt*ast_v + 0.5*dt*dt*acc
                ast_x = xnext
                ast_v = vnext
                prevxmag = xmag
                xmag = np.linalg.norm(ast_x)
            if xmag < 40000:
                print("Warning: asteroid did not make it to full distance")
            self.ast_init_x = float(ast_x[0])
            self.ast_init_y = float(ast_x[1])
            self.ast_init_vx = float(-ast_v[0])
            self.ast_init_vy = float(-ast_v[1])
            self.tries_left = 3
            self.init_asteroid()
            
    def init_asteroid(self):
        self.canvas.ast.set_x(self.ast_init_x)
        self.canvas.ast.set_y(self.ast_init_y)
        self.canvas.ast.set_r(0.0)
        theta = full_atan([self.ast_init_vx, self.ast_init_vy])
        self.canvas.ast_ar.set_r(57.2958*theta)
        self.canvas.update()

    def user_reset(self):
        self.reset_asteroid()
        self.tries_left = 3
        self.nameField.setPlaceholderText(" ")
        
    def launch_missile(self):
        ## Stop user pending animation
        self.usr_pend_anim.stop()
        
        ## Run physics simulation and determine outcome
        self.canvas.frame_ast_x = list()
        self.canvas.frame_ast_r = list()
        self.canvas.ast_dashes = list()
        self.canvas.frame_mis_x = list()
        self.canvas.frame_mis_r = list()
        self.canvas.mis_dashes = list()
        dt = 5
        st_per_fm = 6
        frame_rate = 20
        dashlen = 1500
        ast_x = np.array([self.ast_init_x, self.ast_init_y])
        ast_v = np.array([self.ast_init_vx, self.ast_init_vy])
        ast_last_dash = ast_x.copy()
        mis_x = np.array([self.canvas.mis.get_x(), self.canvas.mis.get_y()])
        theta = 0.0174533*self.canvas.mis.get_r()
        mis_v = 0.001*np.array([np.cos(theta), np.sin(theta)])
        mis_last_dash = mis_x.copy()
        outcome = 0
        coef = -352800
        stct = 0
        while outcome < 2 and (stct < 10000):
            xmag = np.linalg.norm(mis_x)
            acc = (coef/(xmag*xmag*xmag))*mis_x
            vmag = np.linalg.norm(mis_v)
            acc += (0.00098*self.thrustDial.value()/vmag)*mis_v
            vnext = mis_v + dt*acc
            mis_x = mis_x + dt*mis_v + 0.5*dt*dt*acc
            mis_v = vnext
            
            xmag = np.linalg.norm(ast_x)
            acc = (coef/(xmag*xmag*xmag))*ast_x
            vnext = ast_v + dt*acc
            ast_x = ast_x + dt*ast_v + 0.5*dt*dt*acc
            ast_v = vnext
            
            if np.linalg.norm(ast_x - mis_x) < 2000:
                outcome = 2
            elif np.linalg.norm(ast_x) < 6000:
                outcome = 3 
            elif np.linalg.norm(mis_x) < 4000:
                outcome = 4
                
            if np.mod(stct,st_per_fm) == 0:
                fmi = int(stct/st_per_fm)
                self.canvas.frame_ast_x.append(list(ast_x))
                self.canvas.frame_ast_r.append(stct)
                if np.linalg.norm(ast_x - ast_last_dash) >= dashlen:
                    endpt = 0.5*(ast_x + ast_last_dash)
                    self.canvas.ast_dashes.append([ast_last_dash, endpt, fmi])
                    ast_last_dash = ast_x.copy()
                self.canvas.frame_mis_x.append(list(mis_x))
                self.canvas.frame_mis_r.append(57.296*full_atan(mis_v))
                if np.linalg.norm(mis_x - mis_last_dash) >= dashlen:
                    endpt = 0.5*(mis_x + mis_last_dash)
                    self.canvas.mis_dashes.append([mis_last_dash, endpt, fmi])
                    mis_last_dash = mis_x.copy()
                
            stct += 1

        num_fm = len(self.canvas.frame_ast_x)
        sim_len = int(1000*num_fm/frame_rate)

        self.sim_anim = QSequentialAnimationGroup()

        par_anim = QParallelAnimationGroup()
        
        fm_anim = QPropertyAnimation(self.canvas, b'fm')
        fm_anim.setStartValue(0)
        fm_anim.setEndValue(num_fm - 1)
        fm_anim.setDuration(sim_len)
        par_anim.addAnimation(fm_anim)

        st_anim = QPropertyAnimation(self.canvas, b'st')
        st_anim.setStartValue(1)
        st_anim.setEndValue(1)
        st_anim.setDuration(sim_len)
        par_anim.addAnimation(st_anim)

        self.sim_anim.addAnimation(par_anim)
        
        par_anim = QParallelAnimationGroup()
        
        fm_anim = QPropertyAnimation(self.canvas, b'fm')
        fm_anim.setStartValue(0)
        fm_anim.setEndValue(4*frame_rate)
        fm_anim.setDuration(4000)
        par_anim.addAnimation(fm_anim)

        st_anim = QPropertyAnimation(self.canvas, b'st')
        st_anim.setStartValue(outcome)
        st_anim.setEndValue(outcome)
        st_anim.setDuration(4000)
        par_anim.addAnimation(st_anim)

        self.sim_anim.addAnimation(par_anim)

        self.sim_timer = QTimer(self)
        self.sim_timer.setSingleShot(True)
        self.sim_timer.timeout.connect(self.re_init)
        totdelay = sim_len + 5000
        
        self.sim_anim.start()
        self.sim_timer.start(totdelay)
        
        self.thrusterFX.play()
        self.exp_timer = QTimer(self)
        self.exp_timer.setSingleShot(True)
        self.exp_timer.timeout.connect(self.play_explosion)
        self.exp_timer.start(sim_len)
        
    def play_explosion(self):
        self.thrusterFX.stop()
        self.expFX.play()

    def re_init(self):
        self.tries_left -= 1
        if self.tries_left == 0:
            nm = self.nameField.text()
            date = str(datetime.now()).split('.')[0] + '\n'
            score = self.canvas._rnd_hi_scr
            i = 0
            brkloop = False
            while not brkloop and i < len(self.hi_scr_lst):
                if score > int(self.hi_scr_lst[i][1]):
                    self.hi_scr_lst.insert(i, [nm, str(score), date])
                    brkloop = True
                i += 1
            if not brkloop:
                self.hi_scr_lst.append([nm, str(score), date])
            self.save_hi_scores()
            self.update_hi_scr_disp()
            self.nameField.setPlaceholderText(" ")
            self.tries_left = 3
            self.canvas.set_st(0)
            self.canvas.set_fm(0)
            self.canvas._rnd_hi_scr = 0
            self.update_angle()
            self.reset_asteroid()
            self.usr_pend_anim.start()
        else:
            self.canvas.set_st(0)
            self.canvas.set_fm(0)
            self.update_angle()
            self.init_asteroid()
            self.usr_pend_anim.start()

    def manage_clk(self):
        self.pw_box = PasswordBox()
        self.pw_box.show()
        self.hs_box = None
        self.hs_timer = QTimer(self)
        self.hs_timer.timeout.connect(self.check_hs_stat)
        self.hs_timer.setInterval(100)
        self.hs_timer.start()

    def check_hs_stat(self):
        if self.pw_box != None:
            if self.pw_box.clr_to_edit:
                self.pw_box = None
                self.hs_box = HiScoreBox()
                self.hs_box.show()
            elif self.pw_box.cancel_pw_box:
                self.pw_box = None
                self.hs_timer.stop()
        elif self.hs_box != None:
            if self.hs_box.done_editing:
                self.hs_box = None
                self.load_hi_scores()
                self.update_hi_scr_disp()
                self.hs_timer.stop()

    def load_hi_scores(self):
        self.hi_scr_lst = list()
        try:
            inFile = open('C:/ProgramResources/AsteroidDefender/high_scores/high_scores.csv', 'r')
            ln = inFile.readline()
            while ln != '':
                lnlst = ln.split(',')
                if len(lnlst) == 3:
                    self.hi_scr_lst.append(lnlst)
                ln = inFile.readline()
            inFile.close()
        except:
            print('Warning: high score file load failed')

    def save_hi_scores(self):
        outFile = open('C:/ProgramResources/AsteroidDefender/high_scores/high_scores.csv', 'w')
        for ent in self.hi_scr_lst:
            outFile.write(','.join(ent))
        outFile.close()

    def update_hi_scr_disp(self):
        for row in range(1, 11):
            for col in range(0, 3):
                try:
                    stri = self.hi_scr_lst[row-1][col].replace("\n", "")
                    self.hsGrid.itemAtPosition(row, col).widget().setText(stri)
                except:
                    self.hsGrid.itemAtPosition(row, col).widget().setText('--')
        self.update()