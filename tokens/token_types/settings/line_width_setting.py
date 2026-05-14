from __future__ import annotations
from tokens.settings import TSettings
from tokens.token_types.base_token import TBaseToken, TStrResultString, read_number
from typing import TYPE_CHECKING


if TYPE_CHECKING:
    from tokens.token_types.util_types.output_info import TOutputInfo
    from tokens.bohr_walker import TBohrWalker



class TLineWidthSetting(TBaseToken):
    @classmethod
    def check_last(cls, word: str) -> bool:
        return True

    def _get_lines(self, out_info: TOutputInfo) -> list[TStrResultString]:
        return [TStrResultString(out_info=out_info)]

    def create(self, walker: TBohrWalker) -> None:
        num: str = read_number(walker)
        TSettings.width = int(num)
