from tokens.token_types.iterators.iterator_token import TIteratorToken, TIndexIteratorStop


class TLetterIteratorStop(TIndexIteratorStop):
    def _get_point(self) -> str:
        result: str = chr(self._counter + ord('A') - 1)
        self._counter += 1
        return self._upd(result + ".")



class TLetterIteratorToken(TIteratorToken):
    def __init__(self) -> None:
        super().__init__()
        self._iterator: TLetterIteratorStop = TLetterIteratorStop()

    def get_iterator(self) -> TIndexIteratorStop:
        return self._iterator

    def update_number(cls, proto_num: str) -> int:
        return ord(proto_num[0]) - ord('A') + 1
