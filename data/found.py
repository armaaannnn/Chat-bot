import os 

folders=os.listdir("data")
for i in folders:
    print(os.listdir(f"data/ {i}"))