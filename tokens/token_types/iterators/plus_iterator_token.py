from tokens.token_types.iterators.iterator_token import TIteratorToken, TIteratorStop


class TPlusIteratorStop(TIteratorStop):
    def _get_point(self) -> str:
        return self._upd("+")



class TPlusIteratorToken(TIteratorToken):
    def __init__(self) -> None:
        super().__init__()
        self._iterator: TPlusIteratorStop = TPlusIteratorStop()

    def get_iterator(self) -> TPlusIteratorStop:
        return self._iterator