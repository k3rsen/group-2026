class AppError(Exception):
    pass
class ValidationError(AppError):
    pass
class DataFormatError(AppError):
    pass
def parse_grade(value):
    if isinstance(value, bool):
        raise DataFormatError("Неверный формат оценки") from TypeError()
    try:
        if not isinstance(value, (int, str)):
            raise TypeError("Ожидается целое число или строка")
        grade = int(value)
    except (ValueError, TypeError) as e:
        raise DataFormatError("Неверный формат оценки") from e
    if grade < 1 or grade > 5:
        raise ValidationError("Оценка должна быть от 1 до 5")
    return grade