class stocks:
  def read_details(self,name,price,quantity):
   self.name=name
   self.price=price
   self.quantity=quantity
  def update_price(self,new_price):
        self.price += new_price
  def update_quantity(self,new_quantity):
        self.quantity+=new_quantity
  def display(self):
        print("name: ",self.name)
        print("price: ",self.price)
        print("quantity: ",self.quantity)
        print("Total value: ",self.price*self.quantity)
c = stocks()
c.read_details("apple",50000,10)
c.update_price(10000)
c.update_quantity(2)
c.display()

   