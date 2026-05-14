from __future__ import annotations
from tokens.token_types.base_token import TBaseTokenNumber, IWriteable
from tokens.token_types.util_types.result_string import TStrResultString
from abc import ABC, abstractmethod
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from tokens.token_types.util_types.output_info import TOutputInfo



class TIteratorStop(IWriteable, ABC):
    def __init__(self):
        self._first = True

    @abstractmethod
    def _get_point(self) -> str:
        ...

    def _get_lines(self, out_info: TOutputInfo) -> list[TStrResultString]:
        result: TStrResultString = TStrResultString(self._get_point(), out_info=out_info)
        if not self._first:
            result.minus_tabs += 1
        result.has_iterator = True
        self._first = False
        return [result]

    def _upd(self, result: str) -> str:
        return result.ljust(4)



class TIndexIteratorStop(TIteratorStop, ABC):
    def __init__(self, start: int = 1) -> None:
        self._counter: int = start
        super().__init__()

    def set_counter(self, num: int) -> None:
        self._counter = num



class TIteratorToken(TBaseTokenNumber, ABC):
    @classmethod
    def check_last(cls, word: str) -> bool:
        return word == r"\IE"

    @abstractmethod
    def get_iterator(self) -> TIteratorStop:
        ...

    def apply_num(self, num: int) -> None:
        it: TIteratorStop = self.get_iterator()
        if isinstance(it, TIndexIteratorStop):
            it.set_counter(num)

    def _get_lines(self, out_info: TOutputInfo) -> list[TStrResultString]:
        out_info.tabs += 1
        stop = self.get_iterator()._get_lines(out_info)
        result = super()._get_lines(out_info)
        out_info.tabs -= 1
        stop[0] += result[0]
        result[0] = stop[0]
        return result
