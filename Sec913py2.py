products = [
    {"name": "Laptop", "price": 75000},
    {"name": "Smartphone", "price": 30000},
    {"name": "Tablet", "price": 40000},
    {"name": "Headphones", "price": 15000},
]

min_price = int(input("Enter the minimum price: "))
max_price = int(input("Enter the maximum price: "))

filtered = [p for p in products if min_price <= p["price"] <= max_price]

sorted_products = sorted(filtered, key=lambda x: x["price"])

for product in sorted_products:
    print(f"{product['name']}: {product['price']}")
