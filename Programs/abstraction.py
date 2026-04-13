from abc import ABC, abstractmethod

class payment:
    @abstractmethod
    def pay(self,amount):
        pass

class creditcard(payment):
    def pay(self,amount):
        print(amount,"Using credit card")

class Paypal(payment):
    def pay(self,amount):
        print(amount,"Using Paypal")

p = Paypal()
p.pay(1000)

c = creditcard()
c.pay(3000)


    