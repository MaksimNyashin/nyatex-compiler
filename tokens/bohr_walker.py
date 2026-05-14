from config import save_file_source
from tokens.token_bohr import TTokenBohr
from tokens.token_node import TTokenNode
from tokens.token_types.root_token import TRootToken
from os import path
from typing import Optional, Iterable


class TBohrWalker:
    def __init__(self, text: str, bohr: Optional[TTokenBohr] = None) -> None:
        if bohr is None:
            self._bohr: TTokenBohr = TTokenBohr()
        else:
            self._bohr = bohr
        self._cur: TTokenNode = self._bohr.root
        self._text: str = text
        self._ind: int = 0

    def has_next(self) -> bool:
        return self._ind < len(self._text)

    def next(self) -> TTokenNode:
        self._cur = self._cur.to.get(self._text[self._ind], self._bohr.root)
        self._ind += 1
        return self._cur

    def letter(self) -> str:
        return self._text[self._ind]

    @property
    def cur(self) -> TTokenNode:
        return self._cur

def save(text: str, file_source: str) -> None:
    file_dir, filename = file_source.rsplit('/', 1)
    filename =  f"{filename.replace(' ', '_').rsplit('.', 1)[0]}.result2.txt"
    destination = path.join(file_dir, filename)
    with open(destination, "w", encoding="utf-8") as fo:
        fo.write(text)
    print(f"Saved in {destination}")


def token_process(file_sources: Iterable[str]) -> None:
    bohr = TTokenBohr()
    for file_source in file_sources:
        save_file_source(file_source)
        with open(file_source, "r", encoding="utf-8") as fi:
            text = fi.read().replace('\r', '')
        walker: TBohrWalker = TBohrWalker(text=text, bohr = bohr)
        result: TRootToken = TRootToken()
        result.create(walker)
        save(result.to_str(), file_source)