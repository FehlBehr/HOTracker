import os
from fetchCurrentDate import *

def createNewFile():
    if os.path.exists("AmountOfDays.txt"):
        pass
    else:
        with open("AmountOfDays.txt", "x") as file:
            file.write(dateFetcher() + "\n")