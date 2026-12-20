def get_seconds(hours, minutes):
    a = hours * 3600 + minutes * 60
    return a

print(get_seconds(2, 30))