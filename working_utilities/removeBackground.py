# -*- coding: utf-8 -*-
"""
Created on Thu Oct  8 13:40:18 2026

@author: evans
"""

import cv2
import numpy as np

tol = 5

for f in range(0, 1):
    imgfile = f'images/arrows/yellow_arrow{f}wb.png'
    outfile = f'images/arrows/yellow_arrow{f}.png'
    
    
    img = cv2.imread(imgfile, cv2.IMREAD_UNCHANGED)
    
    trnspClr = np.zeros(3, dtype=float)
    trnspClr[0:3] = img[0,0,0:3] ## B, G, R
    clr = np.zeros(3, dtype=float)
    
    rows = np.size(img, 0)
    cols = np.size(img, 1)
    
    for i in range(0, rows):
        for j in range(0, cols):
            clr[0:3] = img[i,j,0:3]
            if np.linalg.norm(clr - trnspClr) <= tol:
                img[i,j,3] = 0
    
    cv2.imwrite(outfile, img)
