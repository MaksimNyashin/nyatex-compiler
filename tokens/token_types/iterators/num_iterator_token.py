from tokens.token_types.iterators.iterator_token import TIteratorToken, TIndexIteratorStop


class TNumIteratorStop(TIndexIteratorStop):
    def _get_point(self) -> str:
        result: str = str(self._counter)
        self._counter += 1
        return self._upd(result + ".")



class TNumIteratorToken(TIteratorToken):
    def __init__(self) -> None:
        super().__init__()
        self._iterator: TNumIteratorStop = TNumIteratorStop()

    def get_iterator(self) -> TIndexIteratorStop:
        return self._iterator

    def update_number(cls, proto_num: str) -> int:
        return int(proto_num)
