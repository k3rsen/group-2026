def group_anagrams(words):
    if not isinstance(words, list):
        raise TypeError("Нужно передать список")
    groups = {}
    for word in words:
        if not isinstance(word, str):
            raise TypeError("Все элементы должны быть строками")
        key = "".join(sorted(word.lower()))
        if key not in groups:
            groups[key] = []
        groups[key].append(word)
    return list(groups.values())