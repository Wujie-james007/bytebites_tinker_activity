from models import Customer, MenuItem, Menu, Order


# --- Helpers ---

def make_burger():
    return MenuItem("Spicy Burger", 10.00, "Entrees", 4.8)

def make_soda():
    return MenuItem("Large Soda", 5.00, "Drinks", 4.1)

def make_shake():
    return MenuItem("Chocolate Shake", 4.99, "Drinks", 4.6)


# --- Order Total Tests ---

def test_calculate_total_with_multiple_items():
    """Adding a $10 burger and $5 soda should produce a $15 total."""
    customer = Customer("Alex")
    order = Order(customer)
    order.add_item(make_burger())
    order.add_item(make_soda())
    assert order.calculate_total() == 15.00


def test_order_total_is_zero_when_empty():
    """An order with no items should have a total of $0."""
    customer = Customer("Alex")
    order = Order(customer)
    assert order.calculate_total() == 0


# --- Menu Filtering Tests ---

def test_filter_by_category_returns_correct_items():
    """Filtering by 'Drinks' should return only drink items."""
    menu = Menu()
    menu.add_item(make_burger())
    menu.add_item(make_soda())
    menu.add_item(make_shake())

    drinks = menu.filter_by_category("Drinks")
    assert len(drinks) == 2
    assert all(item.category == "Drinks" for item in drinks)


def test_filter_by_category_is_case_insensitive():
    """Category filtering should work regardless of case."""
    menu = Menu()
    menu.add_item(make_soda())

    assert len(menu.filter_by_category("drinks")) == 1
    assert len(menu.filter_by_category("DRINKS")) == 1


# --- Menu Sorting Tests ---

def test_sort_by_popularity_descending():
    """Items should be returned sorted from highest to lowest popularity rating."""
    menu = Menu()
    menu.add_item(make_soda())    # rating 4.1
    menu.add_item(make_shake())   # rating 4.6
    menu.add_item(make_burger())  # rating 4.8

    sorted_items = menu.sort_by_popularity()
    ratings = [item.popularity_rating for item in sorted_items]
    assert ratings == sorted(ratings, reverse=True)


# --- Customer Tests ---

def test_customer_stores_name_and_empty_history():
    """A new Customer should store their name and start with an empty purchase history."""
    customer = Customer("Jordan")
    assert customer.name == "Jordan"
    assert customer.purchase_history == []
