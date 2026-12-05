# -*- coding: utf-8 -*-
"""
Spyder Editor

This is a temporary script file.
"""

import os
import sys
import shutil
from pyshortcuts import make_shortcut

if not os.path.exists("C:/ProgramResources"):
    os.mkdir("C:/ProgramResources")
    
if os.path.exists("C:/ProgramResources/AsteroidDefender"):
    shutil.rmtree("C:/ProgramResources/AsteroidDefender")
    
os.mkdir("C:/ProgramResources/AsteroidDefender")

curdir = sys.argv[0].replace("install.exe", "")
curdir = curdir.replace("\\", "/")

shutil.copytree(f"{curdir}dist", "C:/ProgramResources/AsteroidDefender/dist")
shutil.copytree(f"{curdir}audio", "C:/ProgramResources/AsteroidDefender/audio")
shutil.copytree(f"{curdir}images", "C:/ProgramResources/AsteroidDefender/images")
shutil.copytree(f"{curdir}high_scores", "C:/ProgramResources/AsteroidDefender/high_scores")

make_shortcut(script="C:/ProgramResources/AsteroidDefender/dist/main/main.exe",
              name="Asteroid Defender",
              terminal=False)