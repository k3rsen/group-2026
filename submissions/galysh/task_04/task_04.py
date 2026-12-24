def clean_requirements(lines):
    packages = {}
    for line in lines:
        if not isinstance(line, str):
            raise TypeError("Элемент должен быть строкой")
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if line.count("==") != 1:
            continue
        name, version = line.split("==")
        if not name or not version:
            continue
        if not all(c.isascii() and (c.isalnum() or c in "_-") for c in name):
            continue
        parts = version.split(".")
        if not all(part and part.isascii() and part.isdigit() for part in parts):
            continue
        packages[name.lower()] = version
    return [name + "==" + packages[name] for name in sorted(packages)]