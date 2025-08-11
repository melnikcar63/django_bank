from django.db import models

class BankAccount(models.Model):
    owner = models.CharField(max_length=100)
    balance = models.DecimalField(max_digits=12, decimal_places=2)

    def __str__(self):
        return f"{self.owner} - {self.balance}"

    def deposit(self,amount):
        if amount>0:
            self.balance+=amount
        else:
            raise ValueError("баланс не может быть меньше 0")
        self.save()



    def withdraw(self, amount):
        if amount < 0:
            raise ValueError('сумма снятия не может быть меньше нуля')
        elif amount>self.balance:
            raise ValueError('недостаточно средств')
        else:
            self.balance -= amount
        self.save()


