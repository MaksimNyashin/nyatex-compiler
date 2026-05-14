from tokens.token_types.base_token import TBaseToken
from tokens.token_types.util_types.result_string import TStrResultString


CODE_BEG = "┏━━━━━━━━━━━━━━━━━━━━━┥code┝━━━━━━━━━━━━━━━━━━━━━━"
CODE_PREF = "┃ "
CODE_END = "┗━━━━━━━━━━━━━━━━━━━━━┥code┝━━━━━━━━━━━━━━━━━━━━━━"



class TCodeToken(TBaseToken):
    @classmethod
    def check_last(cls, word: str) -> bool:
        return word == r"\codeE"

    def _get_lines(self, out_info):
        result = [TStrResultString(CODE_BEG, out_info=out_info)]
        out_info.code_tab += 1
        result.extend(super()._get_lines(out_info))
        out_info.code_tab -= 1
        result[-1].add(CODE_END)
        result[-1].code_tab -= 1
        return result
