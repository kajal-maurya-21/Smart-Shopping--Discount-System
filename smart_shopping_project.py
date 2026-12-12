print("=====Smart Shopping & Discount System=====")

name = input("enter your name:")

shopping = input("enter shopping items:")
shopping = shopping.split(",")

shopping_amount = int(input("enter your shoping amount:"))

membership = input("enter your membership(yes/no):").lower()

if shopping_amount >= 2000 and membership == "yes":
    discount_percent = 15
elif shopping_amount >= 2000:
    discount_percent = 10
elif membership == "yes":
    discount_percent = 0
else:
    discount_percent = 0

discount_amount = shopping_amount * discount_percent / 100

final_amount = shopping_amount - discount_amount

print("\n====== shopping summary======")
print("customer:", name)
print("shopping items:", shopping)
print("original amount:", shopping_amount)
print("disocunt:", discount_amount)
print("discount amount:", discount_amount)
print("final amount", final_amount)
