def read_number(text):
    try:
        if isinstance(text, bool):
            raise TypeError
        number = int(text)
    except (TypeError, ValueError):
        print("ошибка")
        return None
    else:
        print("успех")
        return number
    finally:
        print("готово")