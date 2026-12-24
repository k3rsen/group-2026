class CountDown:
    def __init__(self, stop):
        if isinstance(stop, bool) or not isinstance(stop, int):
            raise TypeError("stop должно быть целым числом")
        self.stop = stop
    def __iter__(self):
        self.current = self.stop
        return self
    def __next__(self):
        if self.current <= 0:
            raise StopIteration
        result = self.current
        self.current -= 1
        return result