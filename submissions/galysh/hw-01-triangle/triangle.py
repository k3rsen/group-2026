def classify_triangle(a, b, c):
    if a <= 0 or b <= 0 or c <= 0:
        return "не треугольник"
    if a + b <= c or a + c <= b or b + c <= a:
        return "не треугольник"
    if a == b == c:
        return "равносторонний"
    elif a == b or a == c or b == c:
        return "равнобедренный"
    else:
        return "разносторонний"
