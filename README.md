# rawscreen

A capture is kept only when a region still has text after redaction.

`ship` is the new rule. It writes `kept.txt` only when that rule passes. The copied tool `screenredact` is unchanged.

No API key. Python 3.11 or newer and the standard library.

## Run

```bash
python test_rawscreen.py
```
