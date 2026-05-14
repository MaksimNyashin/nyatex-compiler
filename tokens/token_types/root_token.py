from __future__ import annotations
from tokens.token_types.base_token import TBaseToken
from typing import TYPE_CHECKING


class TRootToken(TBaseToken):
    @classmethod
    def check_last(cls, word: str):
        return False
