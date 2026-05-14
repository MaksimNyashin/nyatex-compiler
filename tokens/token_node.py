from tokens.token_types.base_token import TAction


class TTokenNode:
    def __init__(self, depth: int) -> None:
        self.depth: int = depth
        self.to: dict[str, TTokenNode] = dict()
        self.suf: TTokenNode | None = None
        self.action: TAction | None = None
