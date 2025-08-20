actual_amount=float(input("Please enter the product's actual price."))
sale_price=float(input("Please enter the price it was sold at."))
if actual_amount<sale_price:
    profit=sale_price-actual_amount
    print("The profit gained is:",profit)
else:
    print("No Profit!")    