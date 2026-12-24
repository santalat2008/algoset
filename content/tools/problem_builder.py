"""Build graded problem TOML files from Python specs, with verified tests.

Usage (from the repo root):
    python content/tools/problem_builder.py content/tools/specs/*.py

Each spec module defines ``FILE`` (output path under content/uz/problems) and ``PROBLEMS``,
a list of dicts:

    slug, title, difficulty ("Easy" | "Medium" | "Hard"), statement,
    lesson      optional: without it the problem stands alone and is open to everyone
    input_format, output_format, solution            (required)
    brute       independent simple solution; must agree with `solution` on every test
                except those listed in `big` (too slow for it)
    wrong       list of plausible wrong solutions; each must fail at least one test
    tests       hand-written inputs (edge cases); the first `samples` (default 1) are shown
    gen         function(rng) -> input text, called `random` times (default 6)
    big         list of function(rng) -> input text for performance tests
    checker     "normalized" (default) | "exact" | "float_tolerance"
    time_limit_ms  default 1000
    required    default False (bonus problem)

Nothing is written unless every problem passes every check:
  * all code parses as Python 3.8 and avoids 3.9+ standard library calls (Judge0 runs 3.8.1);
  * the reference solution succeeds on every input and runs well inside the time limit;
  * brute and reference agree; every wrong solution fails at least one test;
  * every problem has at least 1 sample, 8+ tests, a unique slug and an existing lesson.
"""
import ast
import importlib.util
import random
import re
import subprocess
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CONTENT = ROOT / "content" / "uz"
PY = sys.executable
BANNED_39PLUS = [
    "removeprefix", "removesuffix", "math.lcm", "functools.cache", "@cache", "bit_count(",
    "pairwise(", "strict=", "zoneinfo", "graphlib", ":=",  # walrus is 3.8 but keep code beginner-friendly
]
MIN_TESTS = 8
MAX_TEST_BYTES = 400_000


def run(code: str, stdin: str, timeout: float):
    with tempfile.NamedTemporaryFile("w", suffix=".py", delete=False, encoding="utf-8") as f:
        f.write(code)
        path = f.name
    try:
        t0 = time.perf_counter()
        p = subprocess.run([PY, "-I", path], input=stdin, capture_output=True, text=True,
                           timeout=timeout, encoding="utf-8")
        return p.returncode, p.stdout, p.stderr, time.perf_counter() - t0
    except subprocess.TimeoutExpired:
        return "timeout", "", "", timeout
    finally:
        Path(path).unlink(missing_ok=True)


def norm(s: str) -> str:
    return "\n".join(line.rstrip() for line in s.replace("\r\n", "\n").strip().split("\n"))


def same(actual: str, expected: str, checker: str, tol: float = 1e-6) -> bool:
    """Mirror of judge.grading.compare_outputs, so the builder judges like the site."""
    act, exp = (actual or "").strip(), (expected or "").strip()
    if checker == "float_tolerance":
        a_tok, e_tok = act.split(), exp.split()
        if len(a_tok) != len(e_tok):
            return False
        for a, e in zip(a_tok, e_tok):
            try:
                diff = abs(float(a) - float(e))
                if diff > tol and diff > tol * abs(float(e)):
                    return False
            except ValueError:
                if a != e:
                    return False
        return True
    if checker == "exact":
        return act.replace("\r\n", "\n") == exp.replace("\r\n", "\n")
    return act.split() == exp.split()


def toml_str(s: str) -> str:
    out = ['"']
    for ch in s:
        if ch == "\\":
            out.append("\\\\")
        elif ch == '"':
            out.append('\\"')
        elif ch == "\n":
            out.append("\\n")
        elif ch == "\t":
            out.append("\\t")
        elif ord(ch) < 0x20 or ch == "\x7f":
            out.append("\\u%04x" % ord(ch))
        else:
            out.append(ch)
    out.append('"')
    return "".join(out)


def toml_ml(s: str) -> str:
    # Multi-line *literal* string: no escape processing, so code like "\n".join(...) is kept as is.
    s = s.strip("\n") + "\n"
    assert "'''" not in s, "text must not contain '''"
    return "'''\n" + s + "'''"


def check_code(label: str, code: str, errors: list):
    try:
        ast.parse(code, feature_version=(3, 8))
    except SyntaxError as e:
        errors.append(f"{label}: not valid Python 3.8: {e}")
    for token in BANNED_39PLUS:
        if token in code:
            errors.append(f"{label}: uses {token!r} (not in Python 3.8 / keep it simple)")


def existing_slugs_and_lessons():
    slugs, lessons = {}, set()
    for path in (CONTENT / "problems").rglob("*.toml"):
        for m in re.finditer(r'^slug = "([^"]+)"', path.read_text(encoding="utf-8"), re.M):
            slugs[m.group(1)] = path
    for md in (CONTENT / "python").rglob("*.md"):
        m = re.search(r"^slug:\s*(\S+)", md.read_text(encoding="utf-8"), re.M)
        if m:
            lessons.add(m.group(1))
    return slugs, lessons


def build_problem(p: dict, errors: list, report: list):
    slug = p["slug"]
    checker = p.get("checker", "normalized")
    tl = p.get("time_limit_ms", 1000) / 1000.0
    rng = random.Random(slug)  # deterministic per problem
    for key in ("solution", "brute"):
        if p.get(key):
            check_code(f"{slug}.{key}", p[key], errors)
    for i, w in enumerate(p.get("wrong", [])):
        check_code(f"{slug}.wrong[{i}]", w, errors)

    inputs, big_idx = [], set()
    for t in p.get("tests", []):
        inputs.append(t)
    for _ in range(p.get("random", 6) if p.get("gen") else 0):
        inputs.append(p["gen"](rng))
    for g in p.get("big", []):
        big_idx.add(len(inputs))
        inputs.append(g(rng))
    seen, uniq, uniq_big = set(), [], set()
    for i, s in enumerate(inputs):
        s = s if s.endswith("\n") or s == "" else s + "\n"
        if s in seen:
            continue
        seen.add(s)
        if i in big_idx:
            uniq_big.add(len(uniq))
        uniq.append(s)
    inputs = uniq
    if len(inputs) < MIN_TESTS:
        errors.append(f"{slug}: only {len(inputs)} distinct tests (need {MIN_TESTS})")
    samples = p.get("samples", 1)

    outputs, worst = [], 0.0
    for i, s in enumerate(inputs):
        if len(s.encode()) > MAX_TEST_BYTES:
            errors.append(f"{slug}: test {i + 1} is {len(s.encode())} bytes")
        rc, out, err, dt = run(p["solution"], s, timeout=10)
        worst = max(worst, dt)
        if rc != 0 or not out.strip():
            errors.append(f"{slug}: reference failed on test {i + 1}: rc={rc} {err.strip()[-200:]}")
            outputs.append("")
            continue
        outputs.append(out)
    if worst > tl * 0.5:
        errors.append(f"{slug}: reference takes {worst:.2f}s locally, too close to the {tl:.1f}s limit")

    if p.get("brute"):
        for i, s in enumerate(inputs):
            if i in uniq_big:
                continue
            rc, out, err, _ = run(p["brute"], s, timeout=20)
            if rc != 0 or not same(out, outputs[i], checker):
                errors.append(f"{slug}: brute disagrees on test {i + 1}: {s[:60]!r} -> ref {norm(outputs[i])[:40]!r} brute {norm(out)[:40]!r} {err.strip()[-120:]}")
                break

    for wi, w in enumerate(p.get("wrong", [])):
        caught = False
        for i, s in enumerate(inputs):
            rc, out, err, _ = run(w, s, timeout=max(2.0, tl * 2))
            if rc != 0 or not same(out, outputs[i], checker):
                caught = True
                break
        if not caught:
            errors.append(f"{slug}: wrong solution #{wi + 1} passes every test — add a test that catches it")

    report.append(f"{slug}: {len(inputs)} tests ({samples} sample), ref {worst:.2f}s, "
                  f"{len(p.get('wrong', []))} wrong caught, brute {'yes' if p.get('brute') else 'no'}")
    return inputs, outputs


def render(p: dict, inputs, outputs) -> str:
    lines = ["[[problem]]",
             *([f"lesson = {toml_str(p['lesson'])}"] if p.get("lesson") else []),
             f"slug = {toml_str(p['slug'])}",
             f"title = {toml_str(p['title'])}",
             f"difficulty = {toml_str(p['difficulty'])}",
             f"required = {'true' if p.get('required', False) else 'false'}",
             f"checker = {toml_str(p.get('checker', 'normalized'))}",
             f"time_limit_ms = {p.get('time_limit_ms', 1000)}",
             f"statement = {toml_ml(p['statement'])}",
             f"input_format = {toml_str(p['input_format'].strip())}",
             f"output_format = {toml_str(p['output_format'].strip())}",
             f"solution = {toml_ml(p['solution'])}", ""]
    samples = p.get("samples", 1)
    for i, (s, o) in enumerate(zip(inputs, outputs)):
        lines += ["[[problem.tests]]", f"sample = {'true' if i < samples else 'false'}",
                  f"input = {toml_str(s)}", f"output = {toml_str(o.replace(chr(13) + chr(10), chr(10)))}", ""]
    return "\n".join(lines)


def main(spec_paths):
    existing, lessons = existing_slugs_and_lessons()
    errors, report, files, new_slugs = [], [], {}, set()
    for sp in spec_paths:
        spec = importlib.util.spec_from_file_location(Path(sp).stem, sp)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        out_path = CONTENT / "problems" / mod.FILE
        chunks = [f"# {mod.HEADER}\n# Generated by content/tools/problem_builder.py from {Path(sp).as_posix().split('content/')[-1]}.\n"
                  "# Do not edit by hand: change the spec and rebuild. Outputs come from the reference solution;\n"
                  "# a brute-force solution and known wrong solutions were checked against every test.\n"]
        for p in mod.PROBLEMS:
            if p.get("lesson") and p["lesson"] not in lessons:
                errors.append(f"{p['slug']}: unknown lesson {p['lesson']}")
            if p["slug"] in new_slugs or (p["slug"] in existing and existing[p["slug"]] != out_path):
                errors.append(f"{p['slug']}: slug already used")
            new_slugs.add(p["slug"])
            inputs, outputs = build_problem(p, errors, report)
            chunks.append(render(p, inputs, outputs))
        files[out_path] = "\n".join(chunks)
    print("\n".join(report))
    if errors:
        print(f"\n{len(errors)} PROBLEM(S) — nothing written:")
        print("\n".join("  - " + e for e in errors))
        sys.exit(1)
    for path, text in files.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")
        print(f"wrote {path.relative_to(ROOT)}")
    print(f"OK: {len(report)} problems")


if __name__ == "__main__":
    main(sys.argv[1:])
