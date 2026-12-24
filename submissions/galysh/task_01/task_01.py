def bin_to_dec(s):
    if not isinstance(s, str):
        raise TypeError("Нужно передать строку")
    if not s:
        raise ValueError("Пустая строка")
    result = 0
    for i in s:
        if i not in "01":
            raise ValueError("Допустимы только 0 и 1")
        result = result * 2 + int(i)
    return result