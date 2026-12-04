#!/usr/bin/env python3
"""Auto-update CONTRIBUTORS.md from the clean submissions/ folder.

The script rebuilds the contributor table directly from ``submissions/*.md``.
It never relies on old table rows, so stale/duplicate rows cannot survive.

Deduplication is layered, in this order:
1. NIM          -> metadata ``**NIM**`` or the numeric filename prefix (``^\\d+``)
2. GitHub user  -> normalized lowercase, without ``@`` or URL wrappers
3. Full name    -> normalized lowercase, punctuation/spaces collapsed

Architect & Infrastructure:
- Dyaksa (@xdyaksa) - Tech Team & Study Jam Lead (https://github.com/xdyaksa)
- Tech Team GDG on Campus Universitas Widyatama (https://github.com/gdgocwidyatama)
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import re
import sys
from typing import List, Optional, Tuple


@dataclass
class Contributor:
    """A single contributor entry shown in CONTRIBUTORS.md."""

    name: str
    username: str
    path: str
    nim: str = ""
    status: str = "Verified"

    @property
    def user_link(self) -> str:
        """Return exactly ``[@username](https://github.com/username)`` or ``-``."""
        username = normalize_username(self.username)
        if not username:
            return "-"
        return f"[@{username}](https://github.com/{username})"

    @property
    def path_link(self) -> str:
        return f"[{self.path}]({self.path})"

    def to_markdown_row(self, index: int) -> str:
        return (
            f"| {index} | {self.name} | {self.user_link} | "
            f"{self.path_link} | {self.status} |"
        )


# ---------------------------------------------------------------------------
# Normalization helpers
# ---------------------------------------------------------------------------

GITHUB_URL_RE = re.compile(
    r"github\.com[/:]([A-Za-z0-9](?:[A-Za-z0-9-]{0,38}))(?=[/?#\s)]|$)",
    re.IGNORECASE,
)
AT_USER_RE = re.compile(r"(?<![\w/])@([A-Za-z0-9](?:[A-Za-z0-9-]{0,38}))")
PLAIN_USER_RE = re.compile(r"^([A-Za-z0-9](?:[A-Za-z0-9-]{0,38}))$")

INVALID_USERNAMES = {
    "",
    "-",
    "username",
    "username-anda",
    "nama",
    "name",
    "github",
    "url",
    "repositori",
    "tugas",
    "submission",
    "submissions",
}


def normalize_username(raw: Optional[str]) -> str:
    """Extract a pure GitHub username from many input shapes.

    Handles ``[@user](https://github.com/user)``, ``https://github.com/user``,
    ``@user``, ``user`` and malformed values such as
    ``@miw30(https://github.com/miw30)`` or
    ``- **URL Repositori Tugas**:``.
    """
    if not raw:
        return ""

    text = str(raw).strip().strip("`").strip()
    if not text:
        return ""

    # Reject leftover template labels instead of turning them into usernames.
    lowered = text.lower()
    if any(
        marker in lowered
        for marker in (
            "url repositori",
            "nama lengkap",
            "program studi",
            "username github",
            "username-anda",
            "<",
            ">",
        )
    ):
        return ""

    # 1. Prefer an explicit GitHub URL (also handles @user(https://...)).
    match = GITHUB_URL_RE.search(text)
    if match:
        candidate = match.group(1)
        return "" if candidate.lower() in INVALID_USERNAMES else candidate

    # 2. Then an @mention.
    match = AT_USER_RE.search(text)
    if match:
        candidate = match.group(1)
        return "" if candidate.lower() in INVALID_USERNAMES else candidate

    # 3. Finally a bare username token.
    cleaned = text.strip().strip("()[]<>.,;:").lstrip("@").strip()
    match = PLAIN_USER_RE.match(cleaned)
    if match:
        candidate = match.group(1)
        return "" if candidate.lower() in INVALID_USERNAMES else candidate

    return ""


def normalize_name(raw: Optional[str]) -> str:
    """Normalize a full name for deduplication/display."""
    if not raw:
        return ""
    name = re.sub(r"<!--.*?-->", " ", str(raw), flags=re.DOTALL)
    name = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", name)
    name = re.sub(r"[*_`#>]", " ", name)
    name = re.sub(r"\s+", " ", name).strip(" -|")
    if name.startswith("(") and name.endswith(")"):
        name = name[1:-1].strip()
    return name


def name_key(raw: Optional[str]) -> str:
    """Normalized name used only as the lowest-priority dedup key."""
    name = normalize_name(raw).lower()
    name = re.sub(r"[^a-z0-9]+", "", name)
    return name


def username_key(raw: Optional[str]) -> str:
    return normalize_username(raw).lower()


def nim_key(raw: Optional[str]) -> str:
    if not raw:
        return ""
    match = re.search(r"\d+", str(raw))
    return match.group(0) if match else ""


# ---------------------------------------------------------------------------
# Markdown parsing
# ---------------------------------------------------------------------------

TABLE_HEADER_REGEX = re.compile(
    r"(\|[\t ]*No[\t ]*\|[\t ]*Nama Lengkap[\t ]*\|[\t ]*Username GitHub[\t ]*\|"
    r"[\t ]*(?:Berkas Submission|Path Submodule|Path Submission)[\t ]*\|[\t ]*Status Verifikasi[\t ]*\|[\t ]*\n"
    r"\|[ \-:\t|]+\|[\t ]*\n)",
    re.IGNORECASE,
)


def parse_metadata(path: Path) -> Tuple[str, str, str]:
    """Extract (name, username, nim) from a submission markdown file."""
    try:
        text = path.read_text(encoding="utf-8")
    except Exception as err:  # pragma: no cover - defensive
        print(f"Notice: unable to read {path}: {err}", file=sys.stderr)
        text = ""

    name_match = re.search(
        r"^[\s>*\-]*\*\*Nama(?: Lengkap)?\*\*\s*:\s*(.+)$",
        text,
        re.IGNORECASE | re.MULTILINE,
    )
    nim_match = re.search(
        r"^[\s>*\-]*\*\*NIM\*\*\s*:\s*(.+)$",
        text,
        re.IGNORECASE | re.MULTILINE,
    )
    user_match = re.search(
        r"^[\s>*\-]*\*\*Username GitHub\*\*\s*:\s*(.+)$",
        text,
        re.IGNORECASE | re.MULTILINE,
    )
    repo_match = re.search(
        r"^[\s>*\-]*\*\*URL Repositori Tugas\*\*\s*:\s*(.+)$",
        text,
        re.IGNORECASE | re.MULTILINE,
    )

    name = normalize_name(name_match.group(1)) if name_match else ""
    nim = nim_key(nim_match.group(1)) if nim_match else ""
    username = normalize_username(user_match.group(1)) if user_match else ""

    # Fallback 1: infer username from the repository URL.
    if not username and repo_match:
        username = normalize_username(repo_match.group(1))

    # Fallback 2: filename prefix + filename-derived name.
    stem = path.stem
    file_nim = re.match(r"^(\d+)", stem)
    if not nim and file_nim:
        nim = file_nim.group(1)
    if not name:
        name = normalize_name(re.sub(r"^\d+[-_]+", "", stem).replace("_", " "))

    return name or stem, username, nim


def parse_contributors_markdown(
    content: str,
) -> Tuple[str, List[Contributor], str]:
    """Split CONTRIBUTORS.md into (prefix, old_entries, suffix)."""
    match = TABLE_HEADER_REGEX.search(content)
    if not match:
        raise ValueError("Could not locate contributors table in CONTRIBUTORS.md")

    prefix = content[: match.end()]
    rest = content[match.end() :]

    table_lines: List[str] = []
    suffix_lines: List[str] = []
    in_table = True

    for line in rest.splitlines(keepends=True):
        if in_table:
            if line.strip().startswith("|"):
                table_lines.append(line.strip())
            else:
                in_table = False
                suffix_lines.append(line)
        else:
            suffix_lines.append(line)

    old_entries: List[Contributor] = []
    for line in table_lines:
        cols = [col.strip() for col in line.split("|")]
        if len(cols) >= 6:
            no, name, username, path_raw, status = (
                cols[1],
                cols[2],
                cols[3],
                cols[4],
                cols[5],
            )
            if "Nama Kamu" in name or "(Nomor)" in no or "Nama Lengkap Anda" in name:
                continue
            path_match = re.search(r"\[([^\]]+)\]", path_raw)
            clean_path = path_match.group(1) if path_match else path_raw
            old_entries.append(
                Contributor(
                    name=name,
                    username=username,
                    path=clean_path,
                    status=status,
                )
            )

    return prefix, old_entries, "".join(suffix_lines).strip()


# ---------------------------------------------------------------------------
# Main synchronization
# ---------------------------------------------------------------------------

def _same_participant(left: Contributor, right: Contributor) -> bool:
    """Layered identity check: NIM > username > name.

    A lower-priority key only merges when it does not contradict a stronger
    identifier. For example, two different NIMs are never merged just because
    the names happen to be similar.
    """
    left_nim = nim_key(left.nim)
    right_nim = nim_key(right.nim)
    left_user = username_key(left.username)
    right_user = username_key(right.username)
    left_name = name_key(left.name)
    right_name = name_key(right.name)

    if left_nim and right_nim:
        return left_nim == right_nim

    if left_user and right_user and left_user == right_user:
        return True

    if left_nim or right_nim or left_user or right_user:
        # A name alone is too weak once a NIM/username exists on either side.
        return False

    return bool(left_name and left_name == right_name)


def _merge_contributor(existing: Contributor, new: Contributor) -> None:
    if len(normalize_name(existing.name)) < len(normalize_name(new.name)):
        existing.name = new.name
    if not normalize_username(existing.username) and new.username:
        existing.username = new.username
    if not existing.nim and new.nim:
        existing.nim = new.nim
    # Prefer the filename that starts with the participant's NIM.
    if existing.nim and new.path.startswith(f"submissions/{existing.nim}_"):
        existing.path = new.path


def scan_submissions(submissions_dir: Path) -> List[Contributor]:
    """Scan only clean ``submissions/*.md`` files (never folders/submodules)."""
    contributors: List[Contributor] = []

    if not submissions_dir.is_dir():
        return contributors

    for path in sorted(submissions_dir.glob("*.md")):
        if path.name.startswith("."):
            continue

        name, username, nim = parse_metadata(path)
        entry = Contributor(
            name=name,
            username=username,
            path=f"submissions/{path.name}",
            nim=nim,
            status="Verified",
        )

        existing = next(
            (candidate for candidate in contributors if _same_participant(candidate, entry)),
            None,
        )
        if existing is not None:
            _merge_contributor(existing, entry)
            continue

        contributors.append(entry)

    # Deterministic order: follow the cleaned submission filename order.
    contributors.sort(key=lambda entry: (entry.path.casefold(), entry.name.casefold()))
    return contributors


def sync_contributors(root: Path) -> bool:
    """Rebuild CONTRIBUTORS.md directly from submissions/*.md."""
    contributors_path = root / "CONTRIBUTORS.md"
    submissions_dir = root / "submissions"

    if not contributors_path.is_file():
        print(f"Error: {contributors_path} does not exist.", file=sys.stderr)
        return False

    content = contributors_path.read_text(encoding="utf-8")
    prefix, old_entries, suffix = parse_contributors_markdown(content)
    entries = scan_submissions(submissions_dir)

    rows = [entry.to_markdown_row(idx) for idx, entry in enumerate(entries, start=1)]
    table_body = "\n".join(rows) + "\n\n" if rows else "\n"
    new_content = f"{prefix}{table_body}{suffix}\n"

    if new_content == content:
        print(f"CONTRIBUTORS.md is already up to date ({len(entries)} contributors).")
        return False

    contributors_path.write_text(new_content, encoding="utf-8")
    print(
        f"Success: rebuilt CONTRIBUTORS.md with {len(entries)} unique contributor(s) "
        f"(removed {max(0, len(old_entries) - len(entries))} stale/duplicate row(s))."
    )
    return True


def main() -> None:
    root = Path(__file__).resolve().parent.parent.parent
    sync_contributors(root)
    sys.exit(0)


if __name__ == "__main__":
    main()
