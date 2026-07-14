import json

# Custom Exception
class ProductNotFoundError(Exception):
    pass
products = [
    {"name": "Laptop", "price": 50000, "category": "Electronics", "quantity": 5},
    {"name": "Mouse", "price": 500, "category": "Electronics", "quantity": 10},
    {"name": "Chair", "price": 1500, "category": "Furniture", "quantity": 2},
    {"name": "Table", "price": 3000, "category": "Furniture", "quantity": 0},
    {"name": "Book", "price": 400, "category": "Stationery", "quantity": 8},
    {"name": "Bag", "price": 1200, "category": "Stationery", "quantity": 3}
]

def low_stock(products, threshold=5):
    for p in products:
        if p["quantity"] < threshold:
            yield p

def expensive_items(products, min_price=1000):
    for p in products:
        if p["price"] > min_price:
            yield p

names = [p["name"].upper() for p in products if p["category"] == "Electronics"]
print("Uppercase Names:", names)


products = list(map(lambda p: {
    "name": p["name"],
    "price": p["price"] * 1.10,
    "category": p["category"],
    "quantity": p["quantity"]
}, products))

print("\nPrice Increased:")
for p in products:
    print(p)


stock = list(filter(lambda p: p["quantity"] > 0, products))

print("\nIn Stock Products:")
for p in stock:
    print(p)

