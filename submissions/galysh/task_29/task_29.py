from functools import wraps
def repeat(n):
    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError("n должно быть целым числом")
    if n < 0:
        raise ValueError("n не может быть отрицательным")
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            result = []
            for i in range(n):
                result.append(func(*args, **kwargs))
            return result
        return wrapper
    return decorator