'''14. Build a dictionary where the keys are product names and the values are their prices.
Implement options to:a. Add a new product b. Update price of an existing product
c. Find products within a given price range'''
def create_product_data():
    p = {
        "Laptop":50000,
        "Mouse": 200,
        "Keyboard": 5000,
        "Monitor": 8000
    }
    return p

def add_product(p, n, pr):
    if n in p:
        print(f"Product '{n}' already exists. Use update option.")
    else:
        p[n] = pr
        print(f"Added '{n}' with price {pr}.")

def update_product_price(p, n, np):
    if n in p:
        op = p[n]
        p[n] = np
        print(f"Updated price of '{n}' from {op} to {np}.")
    else:
        print(f"Product '{n}' not found.")

def find_products_in_range(p, min_pr, max_pr):
    print(f"\n--- Products within {min_pr} - {max_pr} ---")
    fp = {}
    for n, pr in p.items():
        if min_pr <= pr <= max_pr:
            fp[n] = pr
    if fp:
        for n, pr in fp.items():
            print(f"{n}:{pr}")
    else:
        print("No products found in this price range.")

if __name__ == "__main__":
    products = create_product_data()
    print("Initial Products:")
    for n, pr in products.items():
        print(f"{n}: {pr}")

    print("\n--- Adding Products ---")
    add_product(products, "Webcam", 5000)
    add_product(products, "Laptop", 130000)

    print("\nProducts after adding:")
    for n, pr in products.items():
        print(f"{n}: {pr}")

    print("\n--- Updating Product Prices ---")
    update_product_price(products, "Mouse", 300)
    update_product_price(products, "Speaker", 7000)

    print("\nProducts after updating:")
    for n, pr in products.items():
        print(f"{n}: {pr}")

    find_products_in_range(products, 5000, 15000)
    find_products_in_range(products, 1000, 2000)
    find_products_in_range(products, 10000, 20000)
