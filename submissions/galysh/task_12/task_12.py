def analyze_clubs(first, second, roster):
    first_set = set(first)
    second_set = set(second)
    roster_set = set(roster)
    return {
        "any": first_set | second_set,
        "both": first_set & second_set,
        "only_first": first_set - second_set,
        "none": roster_set - (first_set | second_set)
    }