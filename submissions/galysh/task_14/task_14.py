def make_counter(start=0):
    if isinstance(start, bool) or not isinstance(start, int):
        raise TypeError("start должно быть целым числом")
    count = start
    def counter():
        nonlocal count
        count += 1
        return count
    return counter