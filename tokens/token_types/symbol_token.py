from __future__ import annotations
from tokens.symbol_dict import symbol_dict
from tokens.token_types.base_token import IWriteable, TStrResultString
from typing import TYPE_CHECKING


if TYPE_CHECKING:
    from tokens.token_types.util_types.output_info import TOutputInfo

class TSymbolToken(IWriteable):
    _symbols: dict[str, "TSymbolToken"] = dict()
    _symbol: str

    def __new__(cls, symbol: str) -> "TSymbolToken":
        if (res := cls._symbols.get(symbol, None)) is not None:
            return res
        result: TSymbolToken = super(TSymbolToken, cls).__new__(cls)
        result._symbol = symbol
        cls._symbols[symbol] = result
        return result

    def _get_lines(self, out_info: TOutputInfo) -> list[TStrResultString]:
        return [TStrResultString(symbol_dict.get(self._symbol, "?"))]
