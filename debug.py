from customer import Customer
from coffee import Coffee
from order import Order

# Create some customers
customer1 = Customer("Alice")
customer2 = Customer("Bob")
customer3 = Customer("Charlie")

# Create some coffees
latte = Coffee("Latte")
espresso = Coffee("Espresso")
cappuccino = Coffee("Cappuccino")

# Create some orders
order1 = customer1.create_order(latte, 5.0)
order2 = customer1.create_order(espresso, 3.5)
order3 = customer2.create_order(latte, 4.5)
order4 = customer2.create_order(cappuccino, 6.0)
order5 = customer3.create_order(espresso, 3.0)
order6 = customer1.create_order(latte, 5.5)

# Test Customer methods
print("Testing Customer methods:")
print(f"Customer 1 name: {customer1.name}")
print(f"Customer 1 orders: {customer1.orders()}")
print(f"Customer 1 coffees: {customer1.coffees()}")
print()

# Test Coffee methods
print("Testing Coffee methods:")
print(f"Latte orders: {latte.orders()}")
print(f"Latte customers: {latte.customers()}")
print(f"Latte number of orders: {latte.num_orders()}")
print(f"Latte average price: {latte.average_price()}")
print()

# Test Order properties
print("Testing Order properties:")
print(f"Order 1 customer: {order1.customer.name}")
print(f"Order 1 coffee: {order1.coffee.name}")
print(f"Order 1 price: {order1.price}")
print()

# Test most_aficionado class method
print("Testing most_aficionado method:")
best_customer = Customer.most_aficionado(latte)
if best_customer:
    print(f"Best customer for Latte: {best_customer.name}")
else:
    print("No customers found for this coffee")
print()

# Test validation
print("Testing validation:")
try:
    invalid_customer = Customer("ThisNameIsTooLongForValidation")
except Exception as e:
    print(f"Customer validation error: {e}")

try:
    invalid_coffee = Coffee("AB")
except Exception as e:
    print(f"Coffee validation error: {e}")

try:
    invalid_order = Order(customer1, latte, 15.0)
except Exception as e:
    print(f"Order validation error: {e}")
