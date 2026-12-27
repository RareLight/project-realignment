def split(units, east_percent):
    east = units * east_percent // 100
    return east, units - east
