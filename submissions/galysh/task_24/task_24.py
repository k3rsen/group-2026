class BankAccount:
    bank_name = "МИИТ-Банк"
    def __init__(self, owner, balance=0):
        if not isinstance(owner, str):
            raise TypeError("Владелец должен быть строкой")
        if not owner:
            raise ValueError("Имя владельца не должно быть пустым")
        if isinstance(balance, bool) or not isinstance(balance, (int, float)):
            raise TypeError("Баланс должен быть числом")
        if balance < 0:
            raise ValueError("Баланс не может быть отрицательным")
        self.owner = owner
        self.balance = balance
    def deposit(self, amount):
        if isinstance(amount, bool) or not isinstance(amount, (int, float)):
            raise TypeError("Сумма должна быть числом")
        if amount <= 0:
            raise ValueError("Сумма должна быть положительной")
        self.balance += amount
        return self.balance
    def withdraw(self, amount):
        if isinstance(amount, bool) or not isinstance(amount, (int, float)):
            raise TypeError("Сумма должна быть числом")
        if amount <= 0 or amount > self.balance:
            raise ValueError("Недопустимая сумма")
        self.balance -= amount
        return self.balance
    def __repr__(self):
        return f"BankAccount({self.owner!r}, {self.balance})"