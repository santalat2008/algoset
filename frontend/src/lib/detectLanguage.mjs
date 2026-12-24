// Guesses the language of a solution so the editor can switch by itself.
// Returns "python3" | "cpp" | "java" | "javascript", or null when the code does not tell yet.

const SIGNALS = {
  cpp: [
    [/^\s*#\s*include\s*[<"]/m, 10],
    [/\busing\s+namespace\s+std\b/, 10],
    [/\bstd::/, 6],
    [/\b(cout|cerr)\s*<</, 8],
    [/\bcin\s*>>/, 8],
    [/\b(printf|scanf)\s*\(/, 4],
    [/\bint\s+main\s*\(/, 5],
    [/\b(vector|map|set|pair)\s*<[^>\n]+>\s*\w/, 4],
  ],
  java: [
    [/\bpublic\s+(final\s+)?class\s+\w+/, 10],
    [/\bpublic\s+static\s+void\s+main\b/, 10],
    [/\bSystem\.(out|in|err)\b/, 10],
    [/^\s*import\s+java[.x]/m, 10],
    [/\bnew\s+(Scanner|BufferedReader|StringBuilder|ArrayList|HashMap)\b/, 6],
    [/\bString\s*\[\]/, 4],
  ],
  javascript: [
    [/\bconsole\.log\s*\(/, 10],
    [/\brequire\s*\(/, 6],
    [/\bprocess\.(stdin|stdout)\b/, 8],
    [/\b(const|let|var)\s+[\w$[{]/, 4],
    [/\bfunction\s*[\w$]*\s*\([^)]*\)\s*\{/, 5],
    [/=>/, 3],
    [/===|!==/, 4],
  ],
  python3: [
    [/^\s*def\s+\w+\s*\(.*\)\s*(->[^:]+)?:/m, 10],
    [/^\s*(if|elif|else|for|while|class|try|except|with)\b[^{;\n]*:\s*(#.*)?$/m, 6],
    [/\b(input|len|range|enumerate|sorted)\s*\(/, 4],
    [/^\s*print\s*\([^\n]*\)\s*(#.*)?$/m, 4],
    [/^\s*from\s+\w+[\w.]*\s+import\b/m, 8],
    [/^\s*import\s+(sys|math|collections|itertools|heapq|bisect|re|functools)\b/m, 8],
    [/\bfor\s+\w+(\s*,\s*\w+)*\s+in\s/, 4],
    [/^\s*\w+(\s*,\s*\w+)*\s*=\s*(int|float|str|list|map|input)\s*\(/m, 6],
  ],
};

// Text inside quotes must not count: print("cout << x") is still Python.
function withoutStrings(code) {
  return code
    .replace(/^(\s*#\s*include\s*)"[^"\n]*"/gm, '$1"h"')
    .replace(/("""|''')[\s\S]*?\1/g, '""')
    .replace(/(?<!#\s*include\s*)"(\\.|[^"\\\n])*"/g, '""')
    .replace(/'(\\.|[^'\\\n])*'/g, "''")
    .replace(/\/\*[\s\S]*?\*\//g, " ");
}

export function detectLanguage(code) {
  const text = withoutStrings(String(code || ""));
  if (!text.trim()) return null;
  let best = null;
  let bestScore = 0;
  let tie = false;
  for (const [language, signals] of Object.entries(SIGNALS)) {
    const score = signals.reduce((sum, [pattern, weight]) => sum + (pattern.test(text) ? weight : 0), 0);
    if (score > bestScore) {
      best = language;
      bestScore = score;
      tie = false;
    } else if (score === bestScore && score > 0) {
      tie = true;
    }
  }
  return bestScore >= 4 && !tie ? best : null;
}
