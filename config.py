from os import path, mkdir

current_path: str = path.dirname(path.abspath(__file__))
result_folder: str = path.join(current_path, "results")

LETTERS: set[str] = set(
    list(chr(i) for i in range(32, 127)) +
    list(chr(i + ord('а')) for i in range(32)) +
    list(chr(i + ord('А')) for i in range(32)) + ['ё', 'Ё', '\n']
)

ITEM: str = '\t\\I '


# def result_filename(file_source):
#     def update_filename(name):
#         return name.replace("\\", "__").replace("/", "__").replace(":", "_").rsplit(".", 1)[0]
#     if not path.exists(result_folder):
#         mkdir(result_folder)
#     return path.join(result_folder, f"{update_filename(file_source)}.txt")


symbols_source: str = path.join(current_path, "symbols.txt")

cache: str = path.join(current_path, "cache.txt")

def read_file_source() -> str:
    if path.exists(cache):
        with open(cache, "r", encoding="utf-8") as fi:
            return fi.readline()
    else:
        return ""

def save_file_source(file_source: str) -> None:
    with open(cache, "w", encoding="utf-8") as fo:
        fo.write(file_source)