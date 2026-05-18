# Nyatex Builder
## Description
A tool to create conspects in `.txt ` format. It allows to add simple symbols (like in TeX) and to add some indentation.

## How to use
- Run [`main.py`](main.py).
It will open a dialog window to select a source file
The window is opened at the last working directory.
It is possible to select multiple files at the same time.
- Every selected file (preferably with `.nyatex` extension) will be built.
- The result will be stored in the same directory with the same name and `.res2.txt` extension.


## Acceptable symbols
Symbols that can be added are listed in [`symbols.txt`](symbols.txt).
<details>
<summary>Symbols file format </summary>

- Every rule is stored in the following format: `<name>`=`<symbol>`, where `<name>` — is the string from source file that will be replaced with `<symbol>` in the result file
- All spaces before and after `=` are treated as a port of `<name>` and `<symbol>` respectively
- `<name>` should start with `\`
- Any `<name>` should'nt be a prefix of another `name`
- Every rule should be in a separate line
- Empty rows and rows starting with `#` are ignored
</details>

## Iterators
It is possible to add indented iterators with the following commands
- Beginnings (a space after the name is necessary)
    - `\IB ` — Numbered List (default first number is `1`)
    - `\IB0 `— Numbered List with custom first number `0` (can be any integer number)
    - `\ILB ` — Lettered List (default first number is Latin `A`)
    - `\ILBb ` — Lettered List with custom first symbol `b ` (can be any ASCII visible symbol)
    - `\IbB` — Bulleted list
    - `\IDB ` — Dash list (dashes instead of bullets)
    - `\IPLB` — PLused list (pluses instead of bullets)
- `\I ` — New iterator point
- `\IE` — End of iterator (no iterator point)
<details>
<summary>Enumerator example</summary>

In `.nyatex` file:
``` tex
\IB example
\I letter
\ILBa letter.a
\I letter.b\IE
\I bullet
\IbB bullet.1
\I bullet.2\IE
\I dash
\IDB dash.1
\I dash.2\IE
\I plus
\IPLB plus.1
\I plus.2\IE\IE
```
In result file:
```
1.  example
2.  letter
    a.  letter.a
    b.  letter.b
3.  bullet
    •   bullet.1
    •   bullet.2
4.  dash
    —   dash.1
    —   dash.2
5.  plus
    +   plus.1
    +   plus.2
```
</details>

## Block of code
A block of code can be added
It should start with `\codeB` and end with `\codeE`

## Other useful commands
- `\&Wid66` — Sets default width of result in symbols (in the example width is `66`, default is `10^9`). Each lin will be word wrapped to avoid exceeding the specified length. Indentation is included in the count.
- `\NonNL` — Ignores the following `\n` symbol
- `\NL` — Starts a new line
