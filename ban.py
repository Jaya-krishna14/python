class bank:
  def read_details(self,name,acc_no,balance):
   self.name=name
   self.acc_no=acc_no
   self.balance=balance
  def deposit(self,amount):
     self.balance+=amount
     print ("amount deposited: ",amount)
  def withdraw(self,amount):
       if self.balence>=amount:
         self.balance-=amount
         print("amount withdrawn: ",amount)
       else:
         print("insufficient balance")
  def display(self):
          print("name: ",self.name)
          print("account number: ",self.acc_no)
          print("balance: ",self.balance)
b=bank()
b.read_details("jaya krishna",2511873873,5000)
b.display()
