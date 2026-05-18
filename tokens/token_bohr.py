from __future__ import annotations
from config import LETTERS
from tokens.symbol_dict import symbol_dict
from tokens.token_node import TTokenNode, TAction
from tokens.token_types.code_token import TCodeToken
from tokens.token_types.iterators.dash_iterator_token import TDashIteratorToken
from tokens.token_types.iterators.iterator_token import TIteratorToken
from tokens.token_types.iterators.letter_iterator_token import TLetterIteratorToken
from tokens.token_types.iterators.num_iterator_token import TNumIteratorToken
from tokens.token_types.iterators.plus_iterator_token import TPlusIteratorToken
from tokens.token_types.iterators.point_iterator_token import TPointIteratorToken
from tokens.token_types.settings.line_width_setting import TLineWidthSetting
from tokens.token_types.symbol_token import TSymbolToken
from tokens.token_types.util_types.return_code import EReturnCode
from collections import deque
from functools import partial
from typing import cast


class TTokenBohr:
    def __init__(self) -> None:
        symbols: list[tuple[str, TAction]] = [
            (r"\IB%", lambda _: (EReturnCode.IN, TNumIteratorToken())),
            (r"\ILB%", lambda _: (EReturnCode.IN, TLetterIteratorToken())),
            (r"\IPB", lambda _: (EReturnCode.IN, TPointIteratorToken())),
            (r"\IbB", lambda _: (EReturnCode.IN, TPointIteratorToken())),
            (r"\IDB", lambda _: (EReturnCode.IN, TDashIteratorToken())),
            (r"\IPLB", lambda _: (EReturnCode.IN, TPlusIteratorToken())),
            (r"\IE", lambda _: (EReturnCode.OUT, "")),
            (r"\I ", lambda x: (EReturnCode.STAY, cast(TIteratorToken, x).get_iterator())),
            ("\\NoNL\n", lambda _: (EReturnCode.STAY, "")),
            ("\\codeB\n", lambda _: (EReturnCode.IN, TCodeToken())),
            (r"\codeE", lambda _: (EReturnCode.OUT, "")),
            (r"\&Wid", lambda _: (EReturnCode.IN, TLineWidthSetting())),
            (r"\&CopyCode", lambda _: (EReturnCode.STAY, "")),
            (r"\NL", lambda _: (EReturnCode.STAY, "")),
        ]
        symbols.extend(
            (key, partial(lambda x, index: (EReturnCode.STAY, TSymbolToken(index)), index=key))
            for key in symbol_dict.keys()
        )

        self.root: TTokenNode = TTokenNode(0)
        self.preroot: TTokenNode = TTokenNode(-1)
        for key, act in symbols:
            self._add_string(key, act)
        self._build_aho()

    def _add_string(self, key: str, action: TAction) -> None:
        cur: TTokenNode = self.root
        for ch in key:
            if ch == "%":
                break
            if cur.to.get(ch, None) is None:
                cur.to[ch] = TTokenNode(cur.depth + 1)
            cur = cur.to[ch]
        cur.action = action

    def _build_aho(self) -> None:
        self.preroot.suf = self.preroot
        self.root.suf = self.preroot
        for let in LETTERS:
            self.preroot.to[let] = self.root

        deq: deque[TTokenNode] = deque()
        deq.append(self.root)
        while len(deq) > 0:
            cur: TTokenNode = deq.popleft()
            for let in LETTERS:
                assert cur.suf is not None
                if cur.to.get(let, None) is None:
                    cur.to[let] = cur.suf.to[let]
                else:
                    cur.to[let].suf = cur.suf.to[let]
                    deq.append(cur.to[let])
