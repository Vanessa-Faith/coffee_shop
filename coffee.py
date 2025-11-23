class Coffee:
    
    def __init__(self, name):
        self.name = name
    
    @property
    def name(self):
        return self._name
    
    @name.setter
    def name(self, value):
        if not isinstance(value, str):
            raise Exception("name must be a string")
        if len(value) < 3:
            raise Exception("name must be at least 3 characters long")
        self._name = value
    
    def orders(self):
        from order import Order
        return [order for order in Order.all_orders if order.coffee == self]
    
    def customers(self):
        customer_list = []
        for order in self.orders():
            if order.customer not in customer_list:
                customer_list.append(order.customer)
        return customer_list
    
    def num_orders(self):
        return len(self.orders())
    
    def average_price(self):
        orders = self.orders()
        if len(orders) == 0:
            return 0
        
        total = 0
        for order in orders:
            total += order.price
        
        return total / len(orders)
