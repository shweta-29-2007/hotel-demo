print("----- RESTAURANT MENU -----")
print("1. Pizza - Rs. 200")
print("2. Burger - Rs. 100")
print("3. Sandwich - Rs. 80")
print("4. Pasta - Rs. 150")

name = input("Enter customer name: ")
choice = int(input("Enter your food choice (1-4): "))
quantity = int(input("Enter quantity: "))

if choice == 1:
    item = "Pizza"
    price = 200
elif choice == 2:
    item = "Burger"
    price = 100
elif choice == 3:
    item = "Sandwich"
    price = 80
elif choice == 4:
    item = "Pasta"
    price = 150
else:
    print("Invalid choice")
    exit()

total = price * quantity
total = price * quantity
discount = total * 0.05
final_bill = total - discount

print("\n----- CUSTOMER BILL -----")
print("Customer Name:", name)
print("Food Item:", item)
print("Quantity:", quantity)
print("Total Amount: Rs.", total)
print("Discount (5%): Rs.", discount)
print("Final Bill: Rs.", final_bill)
