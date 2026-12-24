import { test } from "node:test";
import assert from "node:assert/strict";
import { detectLanguage } from "../detectLanguage.mjs";

const cases = {
  python3: [
    "n = int(input())\nprint(n * 2)",
    "def solve(a):\n    return a\n",
    "a, b = map(int, input().split())\nif a > b:\n    print(a)\nelse:\n    print(b)",
    "import sys\ndata = sys.stdin.read().split()",
    'print("#include <iostream> cout << x")',
    "for i in range(5):\n    print(i)",
  ],
  cpp: [
    "#include <bits/stdc++.h>\nusing namespace std;\nint main(){ int n; cin >> n; cout << n; }",
    '#include <cstdio>\nint main() {\n  int a; scanf("%d", &a); printf("%d", a);\n}',
    "#include <iostream>\nint main() { std::cout << 1; }",
  ],
  java: [
    "import java.util.*;\npublic class Main { public static void main(String[] args) { System.out.println(1); } }",
    "public class Main {\n  public static void main(String[] a) {\n    Scanner s = new Scanner(System.in);\n  }\n}",
  ],
  javascript: [
    'const lines = require("fs").readFileSync(0, "utf8").split("\\n");\nconsole.log(lines[0]);',
    "let s = 0;\nfor (let i = 0; i < 5; i++) { s += i; }\nconsole.log(s);",
    "function add(a, b) {\n  return a + b;\n}",
  ],
};

for (const [language, samples] of Object.entries(cases)) {
  test(`detects ${language}`, () => {
    for (const code of samples) assert.equal(detectLanguage(code), language, code);
  });
}

test("stays undecided for empty or plain text", () => {
  for (const code of ["", "   ", "x", "42", null]) assert.equal(detectLanguage(code), null);
});
