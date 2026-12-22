def isLeapYear(year):
    if year%400==0:
        return True
    if year%100==0:
        return False
    if year%4==0:
        return True
    return False
def countDays(date):
    parts=date.split("-")
    year=int(parts[0])
    month=int(parts[1])
    day=int(parts[2])
    monthDays=[31,28,31,30,31,30,31,31,30,31,30,31]
    total=0

    for y in range(1971,year):
        if isLeapYear(y):
            total+=366
        else:
            total+=365

    for m in range(month-1):
        total+=monthDays[m]
        if m==1 and isLeapYear(year):
            total+=1        
    total+=day
    
    return total
class Solution(object):
    def daysBetweenDates(self, date1, date2):
        day1=countDays(date1)
        day2=countDays(date2)
        difference=day1-day2
        if difference<0:
            difference=-difference
        return difference