from datetime import datetime

def dateFetcher():
    currentDate = datetime.now().date()
    stringDate = currentDate.strftime("%Y-%m-%d")
    return stringDate