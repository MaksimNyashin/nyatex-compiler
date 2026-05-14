from config import symbols_source


def _parse_symbols() -> dict[str, str]:
        def upd(key, value):
            value = value.replace("\\t", "\t")
            return key, value

        with open(symbols_source, "r", encoding="utf-8") as fi:
            res = fi.read().replace("\r", "").split("\n")
        return dict(upd(*val.split('=', 1)) for val in res if len(val) > 0 and val[0] != "#")

symbol_dict: dict[str, str] = _parse_symbols()
