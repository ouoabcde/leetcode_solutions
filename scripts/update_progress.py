#!/usr/bin/env python3
"""커리큘럼 md의 체크박스를 세어 진행률 블록을 다시 씁니다.

각 md 파일 안의
    <!-- progress:start --> ... <!-- progress:end -->
사이를 덮어씁니다. 마커가 없는 파일은 건너뜁니다.

사용: python3 scripts/update_progress.py
"""
from __future__ import annotations

import re
import sys
from dataclasses import dataclass, field
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent

CURRICULA = [
    ("알고리즘", ROOT / "curriculum-algorithm.md"),
    ("설계", ROOT / "curriculum-design.md"),
]
README = ROOT / "README.md"

START = "<!-- progress:start -->"
END = "<!-- progress:end -->"
BAR_WIDTH = 20

CHECKBOX = re.compile(r"^- \[([ xX])\] (.*)$")
HEADING = re.compile(r"^## (.+)$")
OPTIONAL = re.compile(r"\(선택")


@dataclass
class Section:
    name: str
    done: int = 0
    total: int = 0
    core_done: int = 0
    core_total: int = 0


@dataclass
class Stats:
    sections: list[Section] = field(default_factory=list)

    @property
    def done(self) -> int:
        return sum(s.done for s in self.sections)

    @property
    def total(self) -> int:
        return sum(s.total for s in self.sections)

    @property
    def core_done(self) -> int:
        return sum(s.core_done for s in self.sections)

    @property
    def core_total(self) -> int:
        return sum(s.core_total for s in self.sections)


def collect(text: str) -> Stats:
    stats = Stats()
    current: Section | None = None
    for line in text.splitlines():
        if m := HEADING.match(line):
            current = Section(m.group(1).strip())
            continue
        if (m := CHECKBOX.match(line)) and current is not None:
            if current not in stats.sections:
                stats.sections.append(current)
            checked = m.group(1) != " "
            optional = bool(OPTIONAL.search(m.group(2)))
            current.total += 1
            current.done += checked
            if not optional:
                current.core_total += 1
                current.core_done += checked
    return stats


def pct(done: int, total: int) -> int:
    return round(done * 100 / total) if total else 0


def bar(done: int, total: int) -> str:
    filled = round(done * BAR_WIDTH / total) if total else 0
    return "█" * filled + "░" * (BAR_WIDTH - filled)


def badge(label: str, done: int, total: int) -> str:
    p = pct(done, total)
    color = "lightgrey" if p == 0 else "red" if p < 34 else "yellow" if p < 67 else "brightgreen"
    msg = quote(f"{done}/{total} ({p}%)", safe="")
    return f"![{label}](https://img.shields.io/badge/{quote(label, safe='')}-{msg}-{color})"


def curriculum_block(stats: Stats) -> str:
    lines = [
        badge("progress", stats.done, stats.total),
        "",
        f"`{bar(stats.done, stats.total)}` **{stats.done} / {stats.total}** ({pct(stats.done, stats.total)}%)"
        f" · 필수만 {stats.core_done} / {stats.core_total} ({pct(stats.core_done, stats.core_total)}%)",
        "",
        "| 유형 | 진행 | 완료 |",
        "|------|------|------|",
    ]
    for s in stats.sections:
        lines.append(f"| {s.name} | `{bar(s.done, s.total)}` | {s.done} / {s.total} |")
    return "\n".join(lines)


def readme_block(all_stats: list[tuple[str, Path, Stats]]) -> str:
    lines = []
    for label, path, st in all_stats:
        lines.append(
            f"- [{label}]({path.name}) `{bar(st.done, st.total)}` "
            f"**{st.done} / {st.total}** ({pct(st.done, st.total)}%)"
        )
    d = sum(s.done for _, _, s in all_stats)
    t = sum(s.total for _, _, s in all_stats)
    lines.append(f"- 전체 `{bar(d, t)}` **{d} / {t}** ({pct(d, t)}%)")
    return "\n".join(lines)


def replace_block(text: str, block: str) -> str | None:
    if START not in text or END not in text:
        return None
    pattern = re.compile(re.escape(START) + r".*?" + re.escape(END), re.S)
    return pattern.sub(f"{START}\n{block}\n{END}", text, count=1)


def write_if_changed(path: Path, new_text: str) -> bool:
    old = path.read_text(encoding="utf-8")
    if old == new_text:
        return False
    path.write_text(new_text, encoding="utf-8")
    return True


def main() -> int:
    changed = []
    all_stats = []
    for label, path in CURRICULA:
        if not path.exists():
            continue
        text = path.read_text(encoding="utf-8")
        stats = collect(text)
        all_stats.append((label, path, stats))
        new_text = replace_block(text, curriculum_block(stats))
        if new_text is not None and write_if_changed(path, new_text):
            changed.append(path.name)

    if README.exists():
        text = README.read_text(encoding="utf-8")
        new_text = replace_block(text, readme_block(all_stats))
        if new_text is not None and write_if_changed(README, new_text):
            changed.append(README.name)

    for label, _, st in all_stats:
        print(f"{label}: {st.done}/{st.total} ({pct(st.done, st.total)}%)")
    print("updated:", ", ".join(changed) if changed else "nothing")
    return 0


if __name__ == "__main__":
    sys.exit(main())
