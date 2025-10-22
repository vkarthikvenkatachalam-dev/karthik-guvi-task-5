from _datetime import datetime
date =datetime.now()
get_date = lambda k: k.date()
get_day= lambda k: k.strftime("%A")
get_time = lambda k:k.time()
print("date:",get_date(date))
print("day:",get_day(date))
print("time:",get_time(date))



