class Product:
    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock
        self.sales_history = []

    def sell(self, quantity):
        if quantity <= self.stock:
            self.stock -= quantity
            self.sales_history.append(quantity)
        else:
            print("Not enough stock")

    def total_sold(self):
        return sum(self.sales_history)

    def __str__(self):
        return f"Name: {self.name}, Price: {self.price}, Stock: {self.stock}, Total Sold: {self.total_sold()}"

    def __add__(self, other):
        return self.stock + other.stock


p1 = Product("Wrist Watch", 2000, 20)
p2 = Product("Wall Clock", 800, 30)

p1.sell(2)
p1.sell(3)
p2.sell(10)
p2.sell(5)

print(p1)
print(p2)
print(p1 + p2)
