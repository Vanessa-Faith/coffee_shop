# Coffee Shop Domain Model

## Project Description

This project models a Coffee Shop domain using object-oriented programming principles in Python. It demonstrates relationships between three main entities: Customer, Coffee, and Order.

## Domain Model

The application consists of three classes:

- **Customer**: Represents a customer who can place orders
- **Coffee**: Represents a type of coffee that can be ordered
- **Order**: Represents an order that connects a customer with a coffee and a price

### Relationships

- A Customer can place many Orders
- A Coffee can have many Orders
- An Order belongs to one Customer and one Coffee
- Customer and Coffee have a many-to-many relationship through Order

## Setup Instructions

### Prerequisites

- Python 3.x installed
- pipenv installed (install with `pip install pipenv`)

### Installation

1. Navigate to the project directory:
   ```bash
   cd coffee_shop
   ```

2. Install dependencies using pipenv:
   ```bash
   pipenv install
   ```

3. Activate the virtual environment:
   ```bash
   pipenv shell
   ```

## File Structure

```
coffee_shop/
├── customer.py    # Customer class definition
├── coffee.py      # Coffee class definition
├── order.py       # Order class definition
├── debug.py       # Testing and debugging script
├── Pipfile        # Dependency management
└── README.md      # This file
```

## Class Details

### Customer Class

**Attributes:**
- `name`: String between 1 and 15 characters

**Methods:**
- `orders()`: Returns a list of all orders for this customer
- `coffees()`: Returns a unique list of coffees this customer has ordered
- `create_order(coffee, price)`: Creates a new order for this customer
- `most_aficionado(coffee)`: Class method that returns the customer who spent the most on a given coffee

### Coffee Class

**Attributes:**
- `name`: String with at least 3 characters

**Methods:**
- `orders()`: Returns a list of all orders for this coffee
- `customers()`: Returns a unique list of customers who ordered this coffee
- `num_orders()`: Returns the total number of orders for this coffee
- `average_price()`: Returns the average price of all orders for this coffee

### Order Class

**Attributes:**
- `customer`: Customer instance
- `coffee`: Coffee instance
- `price`: Float between 1.0 and 10.0

**Properties:**
- `customer`: Returns the customer for this order
- `coffee`: Returns the coffee for this order
- `price`: Returns the price of this order

## Usage Example

Run the debug script to see the implementation in action:

```bash
python debug.py
```

### Code Example

```python
from customer import Customer
from coffee import Coffee

# Create customers
alice = Customer("Alice")
bob = Customer("Bob")

# Create coffees
latte = Coffee("Latte")
espresso = Coffee("Espresso")

# Create orders
order1 = alice.create_order(latte, 5.0)
order2 = bob.create_order(latte, 4.5)

# Get customer's orders
print(alice.orders())

# Get coffee's customers
print(latte.customers())

# Get average price for a coffee
print(latte.average_price())

# Find best customer for a coffee
best_customer = Customer.most_aficionado(latte)
print(best_customer.name)
```

## Validation

All classes include input validation:

- Customer name must be a string between 1 and 15 characters
- Coffee name must be a string with at least 3 characters
- Order price must be a float between 1.0 and 10.0
- Order customer must be a Customer instance
- Order coffee must be a Coffee instance

Invalid inputs will raise exceptions with descriptive error messages.

## Testing

To run the debug script and verify functionality:

```bash
python debug.py
```

This will test all methods and demonstrate the relationships between classes.

## Author

Vanessa - Phase 3 Code Challenge
