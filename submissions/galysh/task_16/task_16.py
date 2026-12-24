from pathlib import Path
def folder_size(path):
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(path)
    if not path.is_dir():
        raise NotADirectoryError(path)
    count = 0
    size = 0
    for file in path.iterdir():
        if file.is_file():
            count += 1
            size += file.stat().st_size
    return count, size