from datetime import date
def days_until(target: date, today: date|None=None) -> int:
    return (target-(today or date.today())).days
