def greet_customers():
    print("welcome to lemonade stall!")
    print("fresh lemonade is made just for you!")

greet_customers()

price_per_cup=float(input("enter the price of  per cup="))
number_of_cups=int(input("enter the number of cups="))
def calculate_total(p,c):
    total=p*c
    return total

total_amount=calculate_total(price_per_cup,number_of_cups)
total_amount=round(total_amount,2)
print("total amount is",total_amount)

amount_paid=float(input("enter the amount paid by the customer: "))
def change(paid,total):
    change=paid-total
    return change
change_amount=round(change(amount_paid,total_amount),2)
print("your change amount is=",change_amount)

def thankyou_message(number_of_cups):
    if number_of_cups>=5:
        return("wow big order!thanks for visiting our stall")
    else:
        return("thanks for stopping in our lemonade stall!")

closing_message=thankyou_message(number_of_cups)

print("========final lemonade summary========")
print("price of per cup is",price_per_cup)
print("number of cups is",number_of_cups)
print("total amount which is rounded off is",total_amount)
print("amount paid by you is",amount_paid)
print("change amount is",change_amount)
print("~~~~~~",closing_message,"~~~~~~")




