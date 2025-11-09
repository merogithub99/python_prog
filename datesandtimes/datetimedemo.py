import datetime

date = datetime.date(2025, 1, 2)
today = datetime.date.today()
print(date)
print(f"today date is {today}")

time = datetime.time(12, 30, 0)
currenttime = datetime.datetime.now()

currenttime = currenttime.strftime("%H:%M:%S %m/%d/%Y")
print(time)
print(f"current time is {currenttime}")


target_datetime = datetime.datetime(2020, 1, 2, 12, 30, 1)

current_datetime = datetime.datetime.now()

if target_datetime < current_datetime:
    print(f"target date has passed and it was {target_datetime}")
else:
    print(f"target date has not passed and it is {target_datetime} ")
