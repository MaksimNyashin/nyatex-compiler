class TOutputInfo:
    def __init__(self) -> None:
        self.tabs: int = 0
        self.minus_tabs: int = 0
        self.code_tab: int = 0
        self.has_iterator: bool = False

    def __str__(self) -> str:
        return f"{{tabs={self.tabs}, minus_tabs={self.minus_tabs}, code_tab={self.code_tab}, has_iterator={self.has_iterator}}}"

    def apply_output_info(self, out_info: "TOutputInfo") -> None:
        self.tabs = out_info.tabs
        self.minus_tabs = out_info.minus_tabs
        self.code_tab = out_info.code_tab
        self.has_iterator = out_info.has_iterator
