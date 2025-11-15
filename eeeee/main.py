import math

son = 36
ildiz = math.sqrt(son)
print(ildiz)

import random

list = [10, 20, 30, 40, 50]
tanlov = random.choice(list)
print(tanlov)

from datetime import datetime,date, timedelta
tugilgan_kun = date(2013, 7, 31)
print(tugilgan_kun)
today = date.today()
print(today)
delta = today - tugilgan_kun
print(delta.days)

import os
os.mkdir("yezzz")

import sys
print(sys.version)
