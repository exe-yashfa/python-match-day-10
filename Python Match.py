day = 4
match day:
    case 1:
        print("Monday")
    case 2:
        print("Tuesday")
    case 3:
        print("wednesday")
    case 4:
        print("Thursday")
    case 5:
        print("Friday")
    case 6:
        print("Saturday")
    case 7:
        print("Sunday")

day = 4
match day:
    case 6:
        print("Today is Saturday")
    case 7:
        print("Today is Sunday")
    case _:
        print("Loking forward to the Weekend")

day = 4
match day:
    case 1|2|3|4|5:
        print("Today is Weekend")
    case 6|7:
        print("I Love Weekend")
        
month = 5
day = 4
match day:
  case 1 | 2 | 3 | 4 | 5 if month == 4:
    print("A weekday in April")
  case 1 | 2 | 3 | 4 | 5 if month == 5:
    print("A weekday in May")
  case _:
    print("No match")

day = 3
match day:
    case 3:
        print("Wednesday")
    case _:
        print("Other day")
        


i = 1
while i < 6:
    if i == 1:
         continue
    print(i)
    i = i+1
    print(i)

















    









    
