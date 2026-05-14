from tokens.token_types.iterators.iterator_token import TIteratorToken, TIteratorStop


class TPointIteratorStop(TIteratorStop):
    def _get_point(self) -> str:
        return self._upd("•")



class TPointIteratorToken(TIteratorToken):
    def __init__(self) -> None:
        super().__init__()
        self._iterator: TPointIteratorStop = TPointIteratorStop()

    def get_iterator(self) -> TPointIteratorStop:
        return self._iterator
