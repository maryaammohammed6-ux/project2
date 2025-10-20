item1 = float(input("Enter the first number:"))
item2 = float(input("Enter the second number:"))
item3 = float(input ("Enter the third number:"))
money = float(input("enter your maney:"))
total = item1+item2+item3
print("the total is" ,total)
if total <= money:
    money_left =money-total
    print("the money is enough,money_left:", money_left )
else:
    money_need = total-money
    print("the money is enough you need:", money_need)
