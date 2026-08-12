def displayContentsOfFile():
    with open("AmountOfDays.txt", "r") as file:
        contents = file.read()

    return contents

