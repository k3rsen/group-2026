def iter_valid_rows(lines):
    try:
        iterator = iter(lines)
    except TypeError:
        raise TypeError("Нужно передать итерируемый объект")
    def generate():
        for line in iterator:
            if not isinstance(line, str) or line.count(";") != 1:
                continue
            name, grade = line.split(";")
            name = name.strip()
            grade = grade.strip()
            if not name:
                continue
            try:
                grade = int(grade)
            except ValueError:
                continue
            if 1 <= grade <= 5:
                yield (name, grade)
    return generate()