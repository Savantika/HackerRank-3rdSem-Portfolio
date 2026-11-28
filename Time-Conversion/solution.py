def timeConversion(s):
    period = s[-2:]
    time = s[:8]

    hour = int(time[:2])

    if period == "AM":
        if hour == 12:
            hour = 0
    else:
        if hour != 12:
            hour += 12

    return f"{hour:02d}" + time[2:]
