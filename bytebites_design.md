# ByteBites — Final UML Design

> Refined from the initial Copilot draft using the ByteBites Design Agent. Removed `OrderHistory` (redundant with `Customer.purchase_history`), removed spec-inconsistent methods (`apply_discount`, `validate_user`, `search_by_name`), and trimmed `Menu` to only methods the spec requires.

## Class Diagram

```mermaid
classDiagram
    class Customer {
        +str name
        +list purchase_history
    }

    class MenuItem {
        +str name
        +float price
        +str category
        +float popularity_rating
    }

    class Menu {
        +list items
        +add_item(item: MenuItem)
        +filter_by_category(category: str) list
        +sort_by_popularity() list
    }

    class Order {
        +Customer customer
        +list items
        +add_item(item: MenuItem)
        +calculate_total() float
    }

    Customer "1" --> "0..*" Order : places
    Order "0..*" --> "1..*" MenuItem : contains
    Menu "1" --> "0..*" MenuItem : manages
```

## Class Descriptions

| Class | Responsibility |
|-------|----------------|
| `Customer` | Stores a user's name and their list of past purchases |
| `MenuItem` | Represents a single food/drink item with pricing and metadata |
| `Menu` | Holds all available items; supports category filtering and popularity sorting |
| `Order` | Groups a customer's selected items into a transaction and computes the total |

## Design Decisions

- **No `OrderHistory` class**: The spec says `Customer` tracks "past purchase history" — this is modeled as a simple list on `Customer`, not a separate class.
- **No discount or authentication logic**: The spec does not mention these. They are out of scope.
- **`Menu.sort_by_popularity()`** returns a sorted list rather than mutating `self.items`, keeping the original menu intact.
