def withdraw(balance, amount):
    if isinstance(balance, bool) or not isinstance(balance, (int, float)):
        raise TypeError("Баланс должен быть числом")
    if isinstance(amount, bool) or not isinstance(amount, (int, float)):
        raise TypeError("Сумма должна быть числом")
    if amount <= 0:
        raise ValueError("Сумма должна быть положительной")
    if amount > balance:
        raise ValueError("Недостаточно средств")
    return balance - amount