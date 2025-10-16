from datetime import date, timedelta
dd = int(input("Введіть день:"))
mm = int(input("Введіть місяць:"))
yyyy = int(input("Введіть рік:"))
day = date(yyyy, mm, dd)
yesterday = day - timedelta(days = 1)
print(f"{yesterday.day}.{yesterday.month}.{yesterday.year}")