from __future__ import annotations
from config import LETTERS, save_file_source, symbols_source
from collections import deque
from enum import Enum
from inspect import signature
from os import path
from typing import Callable, Dict, Iterable, Optional, Union, cast


CODE_BEG: str = "┏━━━━━━━━━━━━━━━━━━━━━┥code┝━━━━━━━━━━━━━━━━━━━━━━"
CODE_PREF: str = "┃ "
CODE_END: str = "┗━━━━━━━━━━━━━━━━━━━━━┥code┝━━━━━━━━━━━━━━━━━━━━━━"



class Bohr:
    class ReturnCode(Enum):
        OK = 0
        DEC_LEVEL = 1
        DEC_LEVEL_2 = 2
        INC_LEVEL = 3
        INC_CODE_TAB = 4
        DEC_CODE_TAB = 5
        BEG_COUNTER = 6

    TActionReturn = tuple[ReturnCode, str]
    TAction1 = Callable[[], TActionReturn]
    TAction2 = Callable[[str], TAction1]
    TAction = Union[
        TAction1,
        TAction2,
        str,
        None,
    ]

    class T:
        def __init__(self, dep) -> None:
            self.dep: int = dep
            self.a: Dict[str, Bohr.T] = dict()
            self.action: Bohr.TAction = None
            self.suf: Optional[Bohr.T] = None


    class Counter:
        class ECounterType(Enum):
            NUMBER = 0
            LETTER = 1
            POINT = 2
            DASH = 3
            PLUS = 4

        def __init__(self) -> None:
            self.cnt: list[int] = []
            self.types: list[Bohr.Counter.ECounterType]

        @property
        def tab(self) -> int:
            return len(self.cnt)

        @property
        def level(self) -> int:
            return self.tab - 1

        def get_item(self) -> Bohr.TActionReturn:
            # print(self.cnt)
            self.cnt[self.level] += 1
            result = str(self)
            tab = len(result) // 4 * 4 + 4
            # return (Bohr.ReturnCode.OK if self.cnt[self.level] == 1 else Bohr.ReturnCode.DEC_LEVEL, result.ljust(tab))
            return Bohr.ReturnCode.DEC_LEVEL, result.ljust(tab)

        def begin_subitem(self, val: str | None = None) -> Callable[[], Bohr.TActionReturn]:
            if val is None or val == '':
                val = "1"
            def inner() -> Bohr.TActionReturn:
                self.cnt.append(int(val) - 1)
                self.types.append(Bohr.Counter.ECounterType.NUMBER)
                return Bohr.ReturnCode.BEG_COUNTER, self.get_item()[1]
            return inner

        def begin_letter_subitem(self, val: str | None) -> Callable[[], Bohr.TActionReturn]:
            if val is None or val == '':
                val = "0"
            def inner() -> Bohr.TActionReturn:
                self.cnt.append(int(val))
                self.types.append(Bohr.Counter.ECounterType.LETTER)
                return Bohr.ReturnCode.BEG_COUNTER, self.get_item()[1]
            return inner

        def begin_point_subitem(self) -> Bohr.TActionReturn:
            self.cnt.append(0)
            self.types.append(Bohr.Counter.ECounterType.POINT)
            return Bohr.ReturnCode.BEG_COUNTER, self.get_item()[1]

        def begin_dash_subitem(self) -> Bohr.TActionReturn:
            self.cnt.append(0)
            self.types.append(Bohr.Counter.ECounterType.DASH)
            return Bohr.ReturnCode.BEG_COUNTER, self.get_item()[1]

        def begin_plus_subitem(self) -> Bohr.TActionReturn:
            self.cnt.append(0)
            self.types.append(Bohr.Counter.ECounterType.PLUS)
            return Bohr.ReturnCode.BEG_COUNTER, self.get_item()[1]

        def end_subitem(self) -> Bohr.TActionReturn:
            if self.level >= 0:
                self.cnt.pop()
                self.types.pop()
            return Bohr.ReturnCode.OK, ""

        # def dec_level(self):
        #     self.cnt.pop()
        #     return Bohr.ReturnCode.DEC_LEVEL, ""

        def inc_level(self, value) -> Callable[[], Bohr.TActionReturn]:
            # raise NotImplementedError("inc_level")
            def wrapper() -> Bohr.TActionReturn:
                result = self.begin_subitem()()
                self.cnt[self.level] -= 1
                # return result[0], result[1] + value
                return result[0], value
            return wrapper
            # self.level += 1
            # return Bohr.ReturnCode.INC_LEVEL, ""

        def clear_counter(self) -> Bohr.TActionReturn:
            self.cnt = []
            self.types = []
            return Bohr.ReturnCode.OK, ""

        def __str__(self) -> str:
            # return ".".join(str(self.cnt[ind]) for ind in range(min(self.level + 1, len(self.cnt)))) + "."
            if self.types[self.level] is Bohr.Counter.ECounterType.NUMBER:
                return str(self.cnt[self.level]) + '.'
            elif self.types[self.level] is Bohr.Counter.ECounterType.LETTER:
                return chr(self.cnt[self.level] + ord('A') - 1) + '.'
            elif self.types[self.level] is Bohr.Counter.ECounterType.POINT:
                # return "●"
                return "•"
            elif self.types[self.level] is Bohr.Counter.ECounterType.DASH:
                return "—"
            elif self.types[self.level] is Bohr.Counter.ECounterType.PLUS:
                return "+"
            raise NotImplementedError("No such counter type found")
            # return ".".join(str(i) for i in self.cnt) + "."


    class CodeCounter:
        def __init__(self) -> None:
            self.cnt: int = 0
            self.prefix: list[int] = [0]

        @property
        def tab(self) -> int:
            return self.cnt

        @property
        def pref(self) -> int:
            return self.prefix[-1]

        def beg_code(self) -> Bohr.TActionReturn:
            self.cnt += 1
            return Bohr.ReturnCode.INC_CODE_TAB, CODE_BEG

        def end_code(self) -> Bohr.TActionReturn:
            self.cnt -= 1
            return Bohr.ReturnCode.DEC_CODE_TAB, CODE_END

        def add_pref(self, pref_size) -> None:
            self.prefix.append(pref_size)

        def pop_pref(self) -> None:
            self.prefix.pop()

    class TSettings:
        copy_code: bool
        text_width: int
        def __init__(self, **kwargs) -> None:
            for key, val in kwargs.items():
                self.__dict__[key] = val

        def change_copy_code(self) -> Bohr.TActionReturn:
            self.copy_code = not self.copy_code
            return Bohr.ReturnCode.OK, ""

        def get_code_pref(self) -> str:
            return " " * 2 if self.copy_code else CODE_PREF

        def set_text_width(self, val: str) -> Callable[[], Bohr.TActionReturn]:
            def inner() -> Bohr.TActionReturn:
                self.text_width = int(val)
                return Bohr.ReturnCode.OK, ""
            return inner


    class ResultString(list):
        def __init__(self, level: int, code_level: int, code_pref: int, settings: Bohr.TSettings) -> None:
            self.level: int = level
            self.code_level: int = code_level
            self.code_pref: int = code_pref
            self.settings: Bohr.TSettings = settings
            self.beg_counter: bool = False
            super().__init__()

        def __str__(self) -> str:
            pref = (" " * (4 * self.level + self.code_pref) +
                self.settings.get_code_pref() * self.code_level)
            text = "".join(self)[self.code_pref:]
            space_ind = 0
            while space_ind < len(text) and text[space_ind].isspace():
                space_ind += 1
            if space_ind > 0:
                pref += text[:space_ind]
                text = text[space_ind:]
            # return pref + text
            res = []
            delta = self.settings.text_width - len(pref)
            cur_ind = 0
            while cur_ind < len(text):
                ind = -1
                if cur_ind + delta < len(text):
                    ind = text.rfind(" ", cur_ind, cur_ind + delta)
                if ind == -1:
                    ind = len(text)
                res.append((pref + text[cur_ind: ind]).rstrip())
                if cur_ind == 0:
                    builder = []
                    if self.beg_counter:
                        builder.append(" " * 4)
                    if self.code_level > 0:
                        builder.append("// ")
                    else:
                        builder.append("| ")
                    add = "".join(builder)
                    pref += add
                    delta -= len(add)
                cur_ind = ind + 1
            return "\n".join(res)

    def __init__(self) -> None:
        self.counter = self.Counter()
        self.code_counter = self.CodeCounter()
        self.settings: Bohr.TSettings = Bohr.TSettings(copy_code=False, text_width=10**9)
        symbols: list[tuple[str, Bohr.TAction]] = list(self._parse_symbols())
        # = list((sym, lambda: act) for sym, act in self.parse_symbols())
        # print(list(self.parse_symbols()))
        symbols.extend([
            ("\\I ", self.counter.get_item),
            ("\\IB%", self.counter.begin_subitem),
            ("\\ILB%", self.counter.begin_letter_subitem),
            ("\\IPB ", self.counter.begin_point_subitem),
            ("\\IPLB ", self.counter.begin_plus_subitem),
            ("\\IDB ", self.counter.begin_dash_subitem),
            ("\\IE", self.counter.end_subitem),
            ("\\CC", self.counter.clear_counter),
            ("\\codeB", self.code_counter.beg_code),
            ("\\codeE", self.code_counter.end_code),
            ("\\NL", lambda: (Bohr.ReturnCode.OK, '\n')),
            ("\\NoNL\n", lambda: (Bohr.ReturnCode.OK, "")),
            ("\\&CopyCode", self.settings.change_copy_code),
            ("\\&Wid%", self.settings.set_text_width),
            # ("\n\n", self.counter.end_subitem),
        ])
        # for q in symbols:
        #     print(q[1] if isinstance(q[1], str) else q[1]())
        self.root = Bohr.T(0)
        self.preroot = Bohr.T(-1)
        for key, act in symbols:
            # print(key, act())
            self._build_bohr(key, act)
        self._build_aho()

    def clear(self) -> None:
        self.counter.clear_counter()

    def _parse_symbols(self) -> Iterable[tuple[str, Bohr.TAction]]:
        def upd(key, value) -> tuple[str, Bohr.TAction]:
            value = value.replace("\\t", "\t")
            if key.startswith("\\_"):
                return key, self.counter.inc_level(value)
            else:
                return key, value

        with open(symbols_source, "r", encoding="utf-8") as fi:
            res = fi.read().replace("\r", "").split("\n")
        return (upd(*val.rsplit('=', 1)) for val in res if len(val) > 0 and val[0] != "#")

    def _build_bohr(self, key, action) -> None:
        cur = self.root
        for ch in key:
            if ch == "%":
                break
            if cur.a.get(ch, None) is None:
                cur.a[ch] = Bohr.T(cur.dep + 1)
            cur = cur.a[ch]
        cur.action = action

    def _build_aho(self) -> None:
        self.preroot.suf = self.preroot
        self.root.suf = self.preroot
        for let in LETTERS:
            self.preroot.a[let] = self.root

        deq: deque[Bohr.T] = deque()
        deq.append(self.root)
        while len(deq) > 0:
            cur = deq.popleft()
            for let in LETTERS:
                assert cur.suf is not None
                if cur.a.get(let, None) is None:
                    cur.a[let] = cur.suf.a[let]
                else:
                    cur.a[let].suf = cur.suf.a[let]
                    deq.append(cur.a[let])

    @classmethod
    def _get_value_by_action(
        cls,
        action: TAction,
    ) -> TActionReturn:
        if isinstance(action, str):
            return Bohr.ReturnCode.OK, action
        if action is None:
            return Bohr.ReturnCode.OK, ""
        return cast(Bohr.TAction1, action)()

    def go(self, text: str) -> str:
        cur = self.root
        res: list[Bohr.ResultString] = [Bohr.ResultString(0, 0, 0, self.settings)]
        endl_cnt = 0
        let_ind = 0
        # for let in text:
        while let_ind < len(text):
            let = text[let_ind]
            let_ind += 1
            if let == '\n' and cur.a["\n"].dep < cur.dep + 1:
                endl_cnt += 1
                if endl_cnt == 2:
                    self.counter.end_subitem()
                elif endl_cnt == 3:
                    self.counter.clear_counter()
                res.append(Bohr.ResultString(self.counter.tab, self.code_counter.tab, self.code_counter.pref, self.settings))
                # res[-1].extend(list(self.counter.t()))
            else:
                res[-1].append(let)
                endl_cnt = 0
            cur = cur.a[let]
            if cur.action is not None:
                for _ in range(min(cur.dep, len(res[-1]))):
                    res[-1].pop()
                # print(res[-1])
                cur_action = cur.action
                if callable(cur_action) and len(signature(cur_action).parameters) == 1:
                    # print("here")
                    # print(cur_action)
                    # exit(0)
                    val = []
                    while not text[let_ind].isspace():
                        val.append(text[let_ind])
                        let_ind += 1
                    let_ind += 1
                    new_cur_action = cast(Bohr.TAction2, cur_action)("".join(val))
                    return_code, new_value = self._get_value_by_action(new_cur_action)
                else:
                    return_code, new_value = self._get_value_by_action(cur_action)
                if return_code is Bohr.ReturnCode.BEG_COUNTER:
                    res[-1].beg_counter = True
                elif return_code is Bohr.ReturnCode.DEC_LEVEL:
                    res[-1].beg_counter = True
                    res[-1].level -= 1
                elif return_code is Bohr.ReturnCode.DEC_LEVEL_2:
                    res[-1].level -= 2
                elif return_code is Bohr.ReturnCode.INC_LEVEL:
                    res[-1].level += 1
                elif return_code is Bohr.ReturnCode.INC_CODE_TAB:
                    self.code_counter.add_pref(sum(len(_) for _ in res[-1]))
                elif return_code is Bohr.ReturnCode.DEC_CODE_TAB:
                    self.code_counter.pop_pref()
                    res[-1].code_pref = self.code_counter.pref
                    res[-1].code_level -= 1
                res[-1].extend(list(new_value))
                cur = self.root
        # for row in res:
        #     print(row.level, row)
        # print(f"{res=}")
        return "\n".join(str(row) for row in res)

    @staticmethod
    def save(text: str, file_source: str) -> None:
        # destination = result_filename(file_source)
        file_dir, filename = file_source.rsplit('/', 1)
        filename = f"{filename.replace(' ', '_').rsplit('.', 1)[0]}.result.txt"
        destination = path.join(file_dir, filename)
        with open(destination, "w", encoding="utf-8") as fo:
            fo.write(text)
        print(f"Saved in {destination}")

    @classmethod
    def process(cls, file_sources: Iterable[str]) -> None:
        bohr = Bohr()
        for file_source in file_sources:
            bohr.clear()
            save_file_source(file_source)
            with open(file_source, "r", encoding="utf-8") as fi:
                text = fi.read().replace('\r', '')
            result = bohr.go(text)
            cls.save(result, file_source)
