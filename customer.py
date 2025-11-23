class Customer:
    
    def __init__(self, name):
        self.name = name
    
    @property
    def name(self):
        return self._name
    
    @name.setter
    def name(self, value):
        if not isinstance(value, str):
            raise Exception("name must be a string")
        if len(value) < 1 or len(value) > 15:
            raise Exception("name must be between 1 and 15 characters")
        self._name = value
    
    def orders(self):
        from order import Order
        return [order for order in Order.all_orders if order.customer == self]
    
    def coffees(self):
        coffee_list = []
        for order in self.orders():
            if order.coffee not in coffee_list:
                coffee_list.append(order.coffee)
        return coffee_list
    
    def create_order(self, coffee, price):
        from order import Order
        return Order(self, coffee, price)
    
    @classmethod
    def most_aficionado(cls, coffee):
        from order import Order
        customer_totals = {}
        
        for order in Order.all_orders:
            if order.coffee == coffee:
                if order.customer in customer_totals:
                    customer_totals[order.customer] += order.price
                else:
                    customer_totals[order.customer] = order.price
        
        if not customer_totals:
            return None
        
        max_customer = None
        max_total = 0
        for customer, total in customer_totals.items():
            if total > max_total:
                max_total = total
                max_customer = customer
        
        return max_customer
