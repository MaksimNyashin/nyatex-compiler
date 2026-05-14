from tokens.token_types.iterators.iterator_token import TIteratorToken, TIteratorStop


class TDashIteratorStop(TIteratorStop):
    def _get_point(self) -> str:
        return self._upd("—")



class TDashIteratorToken(TIteratorToken):
    def __init__(self) -> None:
        super().__init__()
        self._iterator: TDashIteratorStop = TDashIteratorStop()

    def get_iterator(self) -> TDashIteratorStop:
        return self._iterator
