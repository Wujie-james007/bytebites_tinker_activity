# ByteBites — Core Data Models
#
# Classes in this module:
#   Customer  — a registered user with a name and purchase history
#   MenuItem  — a single food/drink item with name, price, category, popularity_rating
#   Menu      — the full collection of items; supports filtering and sorting
#   Order     — a transaction grouping a customer's selected items; computes total cost


class Customer:
    def __init__(self, name):
        self.name = name
        self.purchase_history = []


class MenuItem:
    def __init__(self, name, price, category, popularity_rating):
        self.name = name
        self.price = price
        self.category = category
        self.popularity_rating = popularity_rating


class Menu:
    def __init__(self):
        self.items = []

    def add_item(self, item):
        self.items.append(item)

    def filter_by_category(self, category):
        return [item for item in self.items if item.category.lower() == category.lower()]

    def sort_by_popularity(self):
        return sorted(self.items, key=lambda item: item.popularity_rating, reverse=True)


class Order:
    def __init__(self, customer):
        self.customer = customer
        self.items = []

    def add_item(self, item):
        self.items.append(item)

    def calculate_total(self):
        return sum(item.price for item in self.items)


if __name__ == "__main__":
    # Full scenario exercising all methods
    customer = Customer("Alex")

    burger = MenuItem("Spicy Burger", 10.99, "Entrees", 4.8)
    soda = MenuItem("Large Soda", 2.49, "Drinks", 4.1)
    shake = MenuItem("Chocolate Shake", 4.99, "Drinks", 4.6)
    brownie = MenuItem("Brownie", 3.49, "Desserts", 3.9)

    menu = Menu()
    menu.add_item(burger)
    menu.add_item(soda)
    menu.add_item(shake)
    menu.add_item(brownie)

    # Filter by category
    drinks = menu.filter_by_category("Drinks")
    print(f"Drinks: {[d.name for d in drinks]}")  # [Large Soda, Chocolate Shake]

    # Sort by popularity
    by_popularity = menu.sort_by_popularity()
    print(f"By popularity: {[i.name for i in by_popularity]}")  # Spicy Burger, Chocolate Shake, Large Soda, Brownie

    # Build an order and compute total
    order = Order(customer)
    order.add_item(burger)
    order.add_item(soda)
    print(f"Order total: ${order.calculate_total():.2f}")  # $13.48

    # Empty order total
    empty_order = Order(customer)
    print(f"Empty order total: ${empty_order.calculate_total():.2f}")  # $0.00
