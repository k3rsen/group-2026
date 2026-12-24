def accumulator():
    total = 0
    while True:
        number = yield total
        if number is None:
            return total
        total += number