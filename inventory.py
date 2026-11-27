products = []

print("Enter Product Details")
for i in range(1, 4):
    print(f"\nProduct {i}")
    name = input("Name: ").strip().title()

    while True:
        try:
            price = float(input("Unit price: "))
            if price < 0:
                print("Price cannot be negative. Try again.")
                continue
            break
        except ValueError:
            print("Invalid number. Try again.")

    while True:
        try:
            qty = int(input("Quantity in stock: "))
            if qty < 0:
                print("Quantity cannot be negative. Try again.")
                continue
            break
        except ValueError:
            print("Invalid number. Try again.")

    category = input("Category: ").strip().title()

    product = {
        "name": name,
        "price": price,
        "quantity": qty,
        "category": category,
        "available": qty > 0
    }
    products.append(product)

print("\nTask 5: Data Type Inspection")
print(f"Price before conversion (input): str")
print(f"Price after conversion          : {type(products[0]['price']).__name__}")
print(f"Quantity after conversion       : {type(products[0]['quantity']).__name__}")
print(f"Availability status             : {type(products[0]['available']).__name__}")

print("\nTask 4: Record a Sale")
for i, p in enumerate(products, start=1):
    print(f"{i}. {p['name']} (in stock: {p['quantity']})")

while True:
    try:
        choice = int(input("Select product number: "))
        if 1 <= choice <= len(products):
            break
        print("Invalid product number. Try again.")
    except ValueError:
        print("Enter a valid number.")

while True:
    try:
        sold = int(input("Quantity sold: "))
        if sold < 0:
            print("Quantity cannot be negative. Try again.")
            continue
        if sold > products[choice - 1]["quantity"]:
            print(f"Not enough stock. Only {products[choice - 1]['quantity']} available.")
            continue
        break
    except ValueError:
        print("Enter a valid number.")

products[choice - 1]["quantity"] -= sold
products[choice - 1]["available"] = products[choice - 1]["quantity"] > 0

print("\nTask 6: Business Summary")
print("=" * 78)
print(f"{'Product':<15}{'Price':<10}{'Qty':<8}{'Stock Value':<15}{'Available':<12}")
print("=" * 78)

total_inventory = 0
low_stock = []

for p in products:
    value = p["price"] * p["quantity"]
    total_inventory += value
    status = "Yes" if p["available"] else "No"
    print(f"{p['name']:<15}{p['price']:<10.2f}{p['quantity']:<8}{value:<15.2f}{status:<12}")
    if p["quantity"] < 5:
        low_stock.append(p["name"])

print("=" * 78)
print(f"Total inventory value: {total_inventory:.2f}")

if low_stock:
    print(f"Low stock (< 5 units): {', '.join(low_stock)}")
else:
    print("Low stock (< 5 units): None")
print("=" * 78)