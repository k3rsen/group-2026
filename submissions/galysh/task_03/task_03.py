def roman_list(text):
    if not isinstance(text, str):
        raise TypeError("Нужно передать строку")
    values = {
        "I": 1,
        "V": 5,
        "X": 10,
        "L": 50,
        "C": 100,
        "D": 500,
        "M": 1000
    }
    result = []
    number = 0
    i = 0
    while i < len(text):
        if text[i] == "!":
            if number != 0:
                result.append(number)
                number = 0
            i += 1
            continue
        if text[i] not in values:
            raise ValueError("Неизвестный символ")
        current = values[text[i]]
        if i + 1 < len(text) and text[i + 1] != "!":
            if text[i + 1] not in values:
                raise ValueError("Неизвестный символ")
            if current < values[text[i + 1]]:
                number -= current
            else:
                number += current
        else:
            number += current
        i += 1
    if number != 0:
        result.append(number)
    return result