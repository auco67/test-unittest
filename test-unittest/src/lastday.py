import calendar
import datetime

def get_lastday_month():
    today = datetime.date.today()
    last_day = calendar.monthrange(today.year, today.month)[1]
    return datetime.date(today.year, today.month, last_day)

def get_lastday(datetime:datetime.date):
    year = datetime.year
    month = datetime.month
    last_day = calendar.monthrange(year=year, month=month)[1]
    return last_day