from __future__ import annotations
# from bohr import Bohr
from config import read_file_source
from os import path
from tkinter import Tk, filedialog

from tokens.bohr_walker import token_process




def main() -> None:
    root: Tk = Tk()
    root.withdraw()
    f_src = read_file_source()
    if f_src.count("/") > 0:
        file_dir, file_init = read_file_source().rsplit('/', 1)
    else:
        file_dir, file_init = path.dirname(path.realpath(__file__)), ""
    file_sources = filedialog.askopenfilenames(initialdir=file_dir, initialfile=file_init)
    if file_sources == "":
        return
    # Bohr.process(file_sources)
    token_process(file_sources)


if __name__ == '__main__':
    main()


# py D:\pyhton\Add_math_symbols\main.py