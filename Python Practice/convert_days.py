#converting a days into years, month, and week

days = int(input("Enter the days: "))

year = days // 365
days = days % 365

month = days // 30
days = days % 30

week = days // 7


print("Year: ", year)
print("Month: ", month)
print("Week: ", week)