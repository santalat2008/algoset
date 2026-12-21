"""Builds the programs that are sent to the sandbox.

Nothing in this module executes code. It only produces source text that the
configured executor (Judge0 in production) runs in isolation.
"""

import json

FUNCTION_HARNESS = """
import sys
import json

{code}

def _normalize(val):
    if val is None:
        return ""
    if isinstance(val, (list, tuple, dict)):
        return json.dumps(val)
    return str(val).strip()

def _emit(res):
    if res is not None:
        print(_normalize(res))

def _parse_lines(raw_input):
    args = []
    for line in [l for l in raw_input.strip().splitlines() if l.strip()]:
        try:
            args.append(json.loads(line))
        except Exception:
            parts = line.split()
            if len(parts) == 1:
                try:
                    args.append(int(parts[0]))
                except Exception:
                    args.append(parts[0])
            else:
                args.append(line)
    return args

def _parse_tokens(raw_input):
    out = []
    for tok in raw_input.strip().split():
        for conv in (json.loads, int, float):
            try:
                out.append(conv(tok))
                break
            except Exception:
                continue
        else:
            out.append(tok)
    return out

def _run():
    raw_input = sys.stdin.read()
    target_fn = {fn_target}
    if "Solution" in globals() and isinstance(globals()["Solution"], type):
        sol = globals()["Solution"]()
        fn = None
        if target_fn and callable(getattr(sol, target_fn, None)):
            fn = getattr(sol, target_fn)
        else:
            methods = [m for m in dir(sol) if not m.startswith("_") and callable(getattr(sol, m))]
            if methods:
                fn = getattr(sol, methods[0])
        if fn:
            for build in (_parse_lines, _parse_tokens, lambda raw: [raw]):
                try:
                    res = fn(*build(raw_input))
                except TypeError:
                    continue
                _emit(res)
                return
            raise TypeError("Funksiya argumentlari mos kelmadi")
    if callable(globals().get("solve")):
        _emit(globals()["solve"](raw_input))

if __name__ == "__main__":
    _run()
"""

CHECKER_HARNESS = """
import sys
import json

{checker_code}

def _main():
    data = json.loads(sys.stdin.read())
    if not callable(globals().get("check")):
        print(json.dumps({{"ok": False, "msg": "Checker funksiyasi 'check(inp, exp, act)' topilmadi"}}))
        return
    res = globals()["check"](data.get("input", ""), data.get("expected", ""), data.get("actual", ""))
    if isinstance(res, tuple):
        ok, msg = bool(res[0]), (str(res[1]) if len(res) > 1 else "")
    else:
        ok = bool(res)
        msg = "Accepted" if ok else "Wrong Answer"
    print(json.dumps({{"ok": ok, "msg": msg}}))

if __name__ == "__main__":
    _main()
"""


def build_program(code: str, language: str, execution_mode: str, function_name: str | None = None) -> str:
    """Return the source to execute for a user submission."""
    if execution_mode == "standard_io" or language != "python3":
        return code
    fn_target = json.dumps(function_name) if function_name else "None"
    return FUNCTION_HARNESS.format(code=code, fn_target=fn_target)


def build_checker_program(checker_code: str) -> str:
    return CHECKER_HARNESS.format(checker_code=checker_code)


def checker_stdin(input_data: str, expected: str, actual: str) -> str:
    return json.dumps({"input": input_data, "expected": expected, "actual": actual})
