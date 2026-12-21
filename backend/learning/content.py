"""Reading the git-authored curriculum in ``content/uz``.

* ``README.md`` is the manifest: tracks (``## N-YO'NALISH: ...``), modules
  (``### N-bo'lim. Title``) and the ordered lesson links under each module.
* Each lesson file starts with YAML-like frontmatter (slug, title, track, module, order).
* ``problems/<track>/*.toml`` hold graded problems (and external problem links)
  attached to lessons by slug.
"""

import re
import tomllib
from dataclasses import dataclass, field
from pathlib import Path

import markdown

from core.sanitizer import sanitize_html

TRACK_META = {
    "python": {"title": "Python: noldan ilg'or darajagacha", "icon": "terminal", "order": 1,
               "description": "Dasturlashni hech narsa bilmasdan boshlab, Python tilini to'liq o'rganing."},
    "algorithms": {"title": "Algoritmlar", "icon": "cpu", "order": 2,
                   "description": "Murakkablik, saralash, qidiruv, graflar, dinamik dasturlash va boshqalar."},
}

_TRACK_RE = re.compile(r"^##\s+\d+-YO'NALISH:\s*(.+)$", re.IGNORECASE)
_MODULE_RE = re.compile(r"^###\s+(\d+)-bo'lim\.\s*(.+)$", re.IGNORECASE)
_LINK_RE = re.compile(r"\]\(((python|algorithms)/[^)]+\.md)\)")
_FRONTMATTER_RE = re.compile(r"^---\s*\n(.*?)\n---\s*\n", re.DOTALL)


@dataclass
class LessonSpec:
    slug: str
    title: str
    order: int
    path: Path
    body_md: str


@dataclass
class ModuleSpec:
    track: str
    order: int
    title: str
    dir_name: str
    lessons: list[LessonSpec] = field(default_factory=list)

    @property
    def slug(self) -> str:
        return f"{self.track}-{self.dir_name}"


def parse_frontmatter(text: str) -> tuple[dict, str]:
    m = _FRONTMATTER_RE.match(text)
    if not m:
        return {}, text
    meta = {}
    for line in m.group(1).splitlines():
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] == '"':
            value = value[1:-1]
        meta[key.strip()] = value
    return meta, text[m.end():]


def render_markdown(md_text: str) -> str:
    """Markdown -> sanitized HTML. <details> blocks keep Markdown inside them."""
    prepared = re.sub(r"<details>", '<details markdown="1">', md_text)
    html = markdown.markdown(prepared, extensions=["fenced_code", "tables", "sane_lists", "md_in_html"], output_format="html")
    # <summary> must be the first child of <details>, not wrapped in a paragraph.
    html = re.sub(r"<p>\s*(<summary>.*?</summary>)\s*</p>", r"\1", html, flags=re.DOTALL)
    return sanitize_html(html)


def load_manifest(root: Path) -> list[ModuleSpec]:
    readme = (root / "README.md").read_text(encoding="utf-8").replace("\r\n", "\n")
    modules: list[ModuleSpec] = []
    track = None
    current: ModuleSpec | None = None
    for line in readme.splitlines():
        if _TRACK_RE.match(line):
            current = None
            track = None
            continue
        mm = _MODULE_RE.match(line)
        if mm:
            current = None
            pending = (int(mm.group(1)), mm.group(2).strip())
            track = "pending"
            continue
        lm = _LINK_RE.search(line)
        if lm and track is not None:
            rel = lm.group(1)
            track_slug, dir_name = rel.split("/")[0], rel.split("/")[1]
            if current is None or current.dir_name != dir_name or current.track != track_slug:
                current = ModuleSpec(track=track_slug, order=pending[0], title=pending[1], dir_name=dir_name)
                modules.append(current)
            path = root / rel
            meta, body = parse_frontmatter(path.read_text(encoding="utf-8").replace("\r\n", "\n"))
            current.lessons.append(
                LessonSpec(
                    slug=meta["slug"],
                    title=meta.get("title", path.stem),
                    order=len(current.lessons) + 1,
                    path=path,
                    body_md=body.strip() + "\n",
                )
            )
    return modules


def load_problem_files(root: Path) -> list[dict]:
    """All [[problem]] and [[external]] entries from problems/**/*.toml, with file order kept."""
    items = []
    for path in sorted((root / "problems").rglob("*.toml")):
        data = tomllib.loads(path.read_text(encoding="utf-8").replace("\r\n", "\n"))
        for kind in ("problem", "external"):
            for entry in data.get(kind, []):
                items.append({**entry, "_kind": kind, "_file": str(path.relative_to(root))})
    return items
