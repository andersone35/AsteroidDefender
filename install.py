# -*- coding: utf-8 -*-
"""
Spyder Editor

This is a temporary script file.
"""

import os
import shutil
from pyshortcuts import make_shortcut

os.mkdir("C:/ProgramResources")
os.mkdir("C:/ProgramRecources/AsteroidDefender")

shutil.copytree("audio", "C:/ProgramResources/AsteroidDefender")
shutil.copytree("images", "C:/ProgramResources/AsteroidDefender")
shutil.copytree("high_scores", "C:/ProgramResources/AsteroidDefender")

make_shortcut(script="dist/main/main.exe",
              name="Asteroid Defender",
              terminal=False)