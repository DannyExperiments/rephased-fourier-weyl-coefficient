from math import cos, sin, pi
from itertools import product
subtitle='Rudin–Shapiro bands'
title='A thin slice carries the entire coefficient'
formula='Fourier block k'
alt='Nonzero coefficients appear in separated bands. Their magnitudes decrease as their number grows. Each positive band and its reflection still have total absolute mass one.'
notes=['Nonzero coefficients appear in separated bands.', 'Their magnitudes decrease as their number grows.', 'Each positive band and its reflection still have', 'total absolute mass one.']
lines=[]
dots=[]
labels=[]
for k in range(3):
    for i in range(4**k):
        x=(4**k+i)/22
        for sign in (-1,1):
            top=(sign*x,k/3-.4,1/(4**k))
            lines.append(('curve',[(sign*x,k/3-.4,0),top]))
            dots.append(('focus',top))
lines.append(('axis',[(-1.45,0,0),(1.45,0,0)]))
