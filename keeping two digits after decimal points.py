amount = float(input('enter the total amount : '))
tax_rate = float(input('enter the tax rate (in decimal form) : '))

#calculate sales tax
sales_tax = amount * tax_rate
total = amount + sales_tax

#display the result with two digits after the decimal point
print(f'the sales tax is : {sales_tax:.2f}$')
print(f'the total = {total:.3f}$')