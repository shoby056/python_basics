
from datetime import datetime
h=datetime.now()
print(h.year)
print(h.month)
print(h.day)
print(h.hour)
print(h.minute)
print(h.second)
print(h.microsecond)


from datetime import date
# print(date.today())

# from datetime import datetime
d=datetime(2025,11,28,5,44,30)
print(d)


print(h.strftime("%d-%m-%Y"))

print(h.strftime("%A-%B"))


d1=date(2009,6,12)
d2=date(2025,11,28)
diff=d2-d1
print(diff.days)

import time
# print("Start")
# time.sleep(2)
# print("shoby")

seconds=15
for i in range(seconds,0,-1):
    print(i)
    time.sleep(2)
print("time end")


