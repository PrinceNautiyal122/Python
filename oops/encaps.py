class BankAccount:
  def __init__(self,account_number,balance):
    self.account_number=account_number
    self.__balance=balance #private

  def deposit(self,amount):
    self.__balance+=amount
    print(f'Deposited {amount} New Balance {self.__balance}')

  def get_balance(self):
    return self.__balance # controlled access

account=BankAccount('12345',5000)

account.deposit(2000)
print(account.get_balance())

# not access print(account.__balance)
print(account.account_number) #public access yes