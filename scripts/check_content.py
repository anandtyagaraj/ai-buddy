"""Check local Markdown links, catalog indexes and verified-note metadata."""

from datetime import date, datetime, timezone
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r"!?\[[^\]]*\]\((<[^>]+>|[^)\s]+)(?:\s+\"[^\"]*\")?\)")
VERIFIED = re.compile(r"^Last verified: (\d{4}-\d{2}-\d{2})$", re.MULTILINE)


def prose(text: str) -> str:
    return re.sub(r"```[^\n]*\n.*?```", "", text, flags=re.DOTALL)


def local_links(path: Path, text: str) -> list[Path]:
    targets = []
    for match in LINK.finditer(prose(text)):
        url = match.group(1).strip("<>")
        parsed = urlsplit(url)
        if parsed.scheme or parsed.netloc or not parsed.path:
            continue
        targets.append((path.parent / unquote(parsed.path)).resolve())
    return targets


def check_content(root: Path) -> list[str]:
    root = root.resolve()
    errors = []
    files = {
        path: path.read_text(encoding="utf-8-sig")
        for path in sorted(root.rglob("*.md"))
        if not any(part.startswith(".") for part in path.relative_to(root).parts[:-1])
        or path.relative_to(root).parts[0] == ".github"
    }
    links = {path: local_links(path, text) for path, text in files.items()}
    for path, targets in links.items():
        for target in targets:
            if not target.is_relative_to(root):
                errors.append(f"{path.relative_to(root)}: link escapes repository: {target}")
            elif not target.exists():
                errors.append(f"{path.relative_to(root)}: missing local target: {target.relative_to(root)}")

    root_index = root / "README.md"
    for category in sorted((root / "technology-notes").glob("*")):
        if not category.is_dir():
            continue
        category_index = category / "README.md"
        for note in sorted(category.glob("*.md")):
            if note.name == "README.md":
                continue
            for index in (root_index, category_index):
                if note.resolve() not in links.get(index, []):
                    errors.append(f"{index.relative_to(root)}: missing topic: {note.relative_to(root)}")
            text = files[note]
            if "Last verified:" not in text:
                continue
            verified = VERIFIED.search(text)
            try:
                if verified is None:
                    raise ValueError("expected Last verified: YYYY-MM-DD")
                if date.fromisoformat(verified.group(1)) > datetime.now(timezone.utc).date():
                    raise ValueError("verification date is in the future")
            except ValueError as error:
                errors.append(f"{note.relative_to(root)}: {error}")
            for section in ("Short summary", "What it is", "Why it matters", "Small experiment", "Important limits", "References"):
                if f"## {section}\n" not in text:
                    errors.append(f"{note.relative_to(root)}: missing section: {section}")
            references = text.partition("## References\n")[2]
            if not re.search(r"\]\(https://[^)]+\)", references):
                errors.append(f"{note.relative_to(root)}: references need a primary HTTPS source")

    briefing_index = root / "briefings" / "README.md"
    for briefing in sorted((root / "briefings").rglob("*.md")):
        if briefing == briefing_index:
            continue
        try:
            day = date.fromisoformat(briefing.stem)
            expected = Path(f"{day:%Y/%m/%Y-%m-%d}.md")
            if briefing.relative_to(root / "briefings") != expected:
                raise ValueError("expected briefings/YYYY/MM/YYYY-MM-DD.md")
        except ValueError as error:
            errors.append(f"{briefing.relative_to(root)}: {error}")
        if briefing.resolve() not in links.get(briefing_index, []):
            errors.append(f"briefings/README.md: missing briefing: {briefing.relative_to(root)}")
    return errors


def main() -> int:
    errors = check_content(ROOT)
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print("Content checks passed: local file targets, topic indexes, verified notes and briefing paths.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
