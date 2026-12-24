class Vector:
    def __init__(self, *coords):
        for x in coords:
            if isinstance(x, bool) or not isinstance(x, (int, float)):
                raise TypeError("Координаты должны быть числами")
        self.coords = list(coords)
    def __len__(self):
        return len(self.coords)
    def __iter__(self):
        return iter(self.coords)
    def __getitem__(self, index):
        return self.coords[index]
    def __add__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented
        if len(self) != len(other):
            raise ValueError("Векторы должны быть одинаковой длины")
        return Vector(*[self[i] + other[i] for i in range(len(self))])
    def __repr__(self):
        return f"Vector({', '.join(map(str, self.coords))})"