from __future__ import annotations
from tokens.settings import TSettings
from tokens.token_types.util_types.output_info import TOutputInfo
from typing import TYPE_CHECKING, Optional, cast, Iterable
if TYPE_CHECKING:
    from tokens.token_types.base_token import TTokenReturn


class TResultString(TOutputInfo):
    def __init__(self, init_str: Optional[str] = None, out_info: Optional[TOutputInfo] = None) -> None:
        self.items: list[TTokenReturn] = []
        if init_str is not None:
            self.items.append(init_str)
        super().__init__()
        if out_info is not None:
            self.apply_output_info(out_info)

    def add(self, value: TTokenReturn) -> None:
        self.items.append(value)



class TStrResultString(TResultString):
    def build_str(self) -> str:
        # prefix: str = "|___" * (self.tabs - self.minus_tabs) + "**" * self.code_tab
        prefix: str = "    " * (self.tabs - self.minus_tabs) + "  " * self.code_tab
        text: str = "".join(cast(Iterable[str], self.items))

        space_ind: int = 0
        while space_ind < len(text) and text[space_ind].isspace():
            space_ind += 1
        if space_ind > 0:
            prefix += text[:space_ind]
            text = text[space_ind:]
        pr_len = len(prefix)

        res: list[str] = []
        delta: int = TSettings.width - pr_len
        cur_ind: int = 0
        while cur_ind < len(text):
            ind: int = -1
            if cur_ind + delta < len(text):
                ind = text.rfind(" ", cur_ind, cur_ind + delta)
            if ind == -1:
                ind = len(text)
            res.append((prefix + text[cur_ind: ind]).rstrip())
            if cur_ind == 0:
                builder: list[str] = []
                if self.has_iterator:
                    builder.append("    ")
                if self.code_tab > 0:
                    builder.append("// ")
                else:
                    builder.append("| ")
                add: str = "".join(builder)
                prefix += add
                delta -= len(add)
            cur_ind = ind + 1
        return "\n".join(res)

    def __iadd__(self, other: TStrResultString) -> TStrResultString:
        self.items.extend(other.items)
        self.minus_tabs += other.minus_tabs
        self.code_tab += other.code_tab
        self.has_iterator |= other.has_iterator
        return self
