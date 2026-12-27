from datetime import timedelta


def overdue(today, due, closed_days, exhibit):
    while not exhibit and due in closed_days:
        due += timedelta(days=1)
    return today > due
