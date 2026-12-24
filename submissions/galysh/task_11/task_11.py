def student_report(students):
    averages = {}
    with_two = []
    best = None
    best_average = -1
    for name, grades in students:
        if not isinstance(name, str):
            raise TypeError("Имя должно быть строкой")
        if not name:
            raise ValueError("Имя не должно быть пустым")
        if not grades:
            raise ValueError("Список оценок не должен быть пустым")
        for grade in grades:
            if isinstance(grade, bool) or not isinstance(grade, int):
                raise TypeError("Оценка должна быть целым числом")
            if grade < 2 or grade > 5:
                raise ValueError("Оценка должна быть от 2 до 5")
        average = round(sum(grades) / len(grades), 2)
        averages[name] = average
        if 2 in grades:
            with_two.append(name)
        if average > best_average:
            best_average = average
            best = name
    return {
        "averages": averages,
        "best": best,
        "with_two": with_two
    }