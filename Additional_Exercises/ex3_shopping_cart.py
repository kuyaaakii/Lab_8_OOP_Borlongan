class Product:
    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock


class ShoppingCart:
    def __init__(self):
        self.items = {}  # product name -> [Product, quantity]

    def add(self, product, qty):
        if qty <= 0:
            return "Error: quantity must be at least 1."
        in_cart = self.items[product.name][1] if product.name in self.items else 0
        if in_cart + qty > product.stock:
            return (f"Error: only {product.stock} '{product.name}' in stock "
                    f"({in_cart} already in your cart).")
        if product.name in self.items:
            self.items[product.name][1] += qty
        else:
            self.items[product.name] = [product, qty]
        return f"Added {qty} x {product.name} to the cart."

    def remove(self, name, qty):
        if name not in self.items:
            return f"Error: '{name}' is not in your cart."
        if qty <= 0:
            return "Error: quantity must be at least 1."
        if qty >= self.items[name][1]:
            del self.items[name]
            return f"Removed {name} from the cart."
        self.items[name][1] -= qty
        return f"Removed {qty} x {name} from the cart."

    def total(self):
        return sum(p.price * q for p, q in self.items.values())

    def display(self):
        if not self.items:
            print("Your cart is empty.")
            return
        print("\n--- Your Cart ---")
        for p, q in self.items.values():
            print(f"{p.name:<12} x{q:<3} @ P{p.price:>8,.2f} = P{p.price * q:>10,.2f}")
        print(f"{'TOTAL':<26}      P{self.total():>10,.2f}")


def read_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def main():
    catalog = [
        Product("Laptop", 35000.00, 5),
        Product("Mouse", 500.00, 20),
        Product("Keyboard", 1500.00, 10),
        Product("Monitor", 8000.00, 3),
    ]
    cart = ShoppingCart()

    while True:
        print("\n===== SHOP MENU =====")
        print("1. View products")
        print("2. Add item to cart")
        print("3. Remove item from cart")
        print("4. View cart and total")
        print("5. Checkout / Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            print("\n--- Products ---")
            for i, p in enumerate(catalog, start=1):
                print(f"{i}. {p.name:<10} P{p.price:>10,.2f}  (stock: {p.stock})")
        elif choice == "2":
            num = read_int("Product number: ")
            if not 1 <= num <= len(catalog):
                print("Error: invalid product selection.")
                continue
            qty = read_int("Quantity: ")
            print(cart.add(catalog[num - 1], qty))
        elif choice == "3":
            name = input("Product name to remove: ").strip().title()
            qty = read_int("Quantity to remove: ")
            print(cart.remove(name, qty))
        elif choice == "4":
            cart.display()
        elif choice == "5":
            cart.display()
            print("Thank you for shopping!")
            break
        else:
            print("Invalid choice. Please select 1-5.")


main()
