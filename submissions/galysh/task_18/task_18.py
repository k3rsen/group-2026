from pathlib import Path
import hashlib
def find_duplicate_files(root):
    root = Path(root)
    if not root.exists():
        raise FileNotFoundError(root)
    sizes = {}
    for file in root.rglob("*"):
        if file.is_file():
            size = file.stat().st_size
            sizes.setdefault(size, []).append(file)
    groups = {}
    for files in sizes.values():
        if len(files) < 2:
            continue
        for file in files:
            with open(file, "rb") as f:
                digest = hashlib.sha256(f.read()).hexdigest()
            groups.setdefault(digest, []).append(file.relative_to(root).as_posix())
    result = [sorted(paths) for paths in groups.values() if len(paths) > 1]
    return sorted(result, key=lambda paths: paths[0])