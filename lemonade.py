def greet_customer():
    print("welcom to my lemonade stand!")
    print("fresh lemonade,made just for you!")
greet_customer()
price_per_cup=float(input("enter the price per cup in dollars:"))
cups_sold=int(input("enter the number of cups sold:"))
def  calculate_total(price,cup):
    total=price*cup
    return total
total_cost=calculate_total(price_per_cup,cups_sold)
rounded_total=round(total_cost,2)
print("total cost:",rounded_total)
amount_paid=float(input("enter the amount paid by the customer:"))
def calculate_charge(paid,total):
    change=paid-total
    return change
change_due=calculate_charge(amount_paid,rounded_total)
rounded_change=round(change_due,2)
def thank_you_message(cups):
    if cups>5:
        return"wow,big order! thanks so much for your support!"
    else:
        return"thanks for stopping by the stand"
closing_message=thank_you_message(cups_sold)
print("")
print("===== LEMONADE STAND RECEIPT")
print("PRICE PER CUP:",price_per_cup)
print("CUPS SOLD:",cups_sold)
print("TOTAL COST:",rounded_total)
print("AMOUNT PAID:",amount_paid)  
print("CHANGE DUE:",rounded_change)  
print(closing_message)
print("==============================")