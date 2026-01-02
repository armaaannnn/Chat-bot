import os

if(not os.path.exists("data")):
    os.mkdir("data")

for i in range(1,20):
    os.mkdir(f"data/day {i+1}")
    