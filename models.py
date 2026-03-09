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


class Order:
    def __init__(self, customer):
        self.customer = customer
        self.items = []


if __name__ == "__main__":
    # Quick smoke test — confirm attributes store correctly
    customer = Customer("Alex")
    print(f"Customer: {customer.name}, history: {customer.purchase_history}")

    burger = MenuItem("Spicy Burger", 10.99, "Entrees", 4.8)
    soda = MenuItem("Large Soda", 2.49, "Drinks", 4.1)
    print(f"Item: {burger.name}, ${burger.price}, {burger.category}, rating: {burger.popularity_rating}")
    print(f"Item: {soda.name}, ${soda.price}, {soda.category}, rating: {soda.popularity_rating}")

    menu = Menu()
    menu.items.append(burger)
    menu.items.append(soda)
    print(f"Menu has {len(menu.items)} items")

    order = Order(customer)
    order.items.append(burger)
    print(f"Order for {order.customer.name} has {len(order.items)} item(s)")
