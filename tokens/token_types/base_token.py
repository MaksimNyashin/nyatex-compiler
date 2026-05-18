from __future__ import annotations
from tokens.token_types.util_types.output_info import TOutputInfo
from tokens.token_types.util_types.result_string import TResultString
from tokens.token_types.util_types.result_string import TStrResultString
from tokens.token_types.util_types.return_code import EReturnCode
from abc import ABC, abstractmethod
from typing import Callable, Union, TYPE_CHECKING, cast
if TYPE_CHECKING:
    from tokens.bohr_walker import TBohrWalker


def read_number(walker: TBohrWalker) -> str:
    val: list[str] = []
    while not walker.letter().isspace():
        val.append(walker.letter())
        walker.next()
    walker.next()
    return "".join(val)



class IWriteable(ABC):
    @abstractmethod
    def _get_lines(self, out_info: TOutputInfo) -> list[TStrResultString]:
        ...



class TBaseToken(IWriteable, ABC):
    def __init__(self) -> None:
        self.lines: list[TResultString] = []

    def to_str(self) -> str:
        out_info: TOutputInfo = TOutputInfo()
        return "\n".join(line.build_str() for line in self._get_lines(out_info))

    def _get_lines(self, out_info: TOutputInfo) -> list[TStrResultString]:
        result: list[TStrResultString] = []
        for line in self.lines:
            result.append(TStrResultString(out_info=out_info))
            for item in line.items:
                if isinstance(item, str):
                    result[-1].add(item)
                else:
                    lines = item._get_lines(out_info)
                    result[-1] += lines[0]
                    if len(lines) > 1:
                        result.extend(lines[1:])
        return result

    @classmethod
    @abstractmethod
    def check_last(cls, word: str) -> bool:
        ...

    @classmethod
    def have_after_num(cls) -> bool:
        return False

    def create(self, walker: TBohrWalker) -> None:
        self.lines.append(TResultString())
        while walker.has_next():
            let: str = walker.letter()
            if let == '\n' and walker.cur.to['\n'].depth < walker.cur.depth + 1:
                self.lines.append(TResultString())
            else:
                self.lines[-1].add(let)
            walker.next()
            if walker.cur.action is not None:
                cur_str: list[str] = []
                for _ in range(walker.cur.depth):
                    if len(self.lines[-1].items) == 0 or not isinstance(self.lines[-1].items[-1], str):
                        break
                    cur_str.append(self.lines[-1].items[-1])
                    self.lines[-1].items.pop()
                return_code, value = walker.cur.action(self)
                self.lines[-1].add(value)
                if self.check_last("".join(reversed(cur_str))):
                    assert return_code is EReturnCode.OUT
                    return
                elif return_code is EReturnCode.IN:
                    assert isinstance(value, TBaseToken)
                    cast(TBaseToken, value).create(walker)
                else:
                    assert return_code is EReturnCode.STAY



class TBaseTokenNumber(TBaseToken, ABC):
    @classmethod
    def have_after_num(cls) -> bool:
        return True

    @abstractmethod
    def apply_num(self, num: int) -> None:
        ...

    def update_number(cls, proto_num: str) -> int:
        return 0

    def create(self, walker: TBohrWalker) -> None:
        val_str = read_number(walker)
        if val_str:
            self.apply_num(self.update_number(val_str))
        super().create(walker)




TTokenReturn = Union[IWriteable, str]
TAction = Callable[[TBaseToken], tuple[EReturnCode, TTokenReturn]]
