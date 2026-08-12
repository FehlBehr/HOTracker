from fetchCurrentDate import *

def get_last_entry():
    try:
        with open("AmountOfDays.txt", "r") as file:
            lines = file.readlines()
            if lines:
                last_line = lines[-1].strip()
                if last_line:
                    last_number = int(last_line.split('.')[0])
                    last_date = last_line.split('. ')[1]
                    return last_number, last_date
                else:
                    return 0, None
            else:
                return 0, None
    except FileNotFoundError:
        return 0, None
    except (ValueError, IndexError):
        return 0, None


def writeDateToFile():
    last_number, last_date = get_last_entry()

    current_date = dateFetcher()
    if last_date != current_date:
        new_number = last_number + 1

        with open("AmountOfDays.txt", "a") as file:
            file.write(f"{new_number}. {current_date}\n")
