"""
update_people_notes.py
Restructure every person note in the Life vault to the new Person template
layout, keeping all of the note's own content.

Runs entirely on your computer. Nothing is sent anywhere.

  Put this script in the vault at .ai-commands/scripts/ and it finds the vault\
  by itself (it walks up to the folder containing .obsidian):
      python .ai-commands/scripts/update_people_notes.py           (check)
      python .ai-commands/scripts/update_people_notes.py --apply   (apply)

  Or: the vault path (and optionally the template path) is read from a .env file
  next to this script:
      VAULT_PATH=C:\\Users\\remko\\Documents\\Life
      PERSON_TEMPLATE=
  With that in place you can just run:  python update_people_notes.py  [--apply]

  Dry run (changes nothing, just reports):
      python update_people_notes.py --vault "C:\\path\\to\\Life"

  Preview one note's new version in the console (nothing is written):
      python update_people_notes.py --vault "C:\\path\\to\\Life" --show "Note name"

  Apply (zips a backup to your home folder first):
      python update_people_notes.py --vault "C:\\path\\to\\Life" --apply

  Optionally also overwrite the template file itself:
      ... --apply --template "C:\\path\\to\\Life\\Templates\\Person template.md"

What it does per note:
  * Frontmatter: reorders keys to the template order and adds missing template
    keys as empty. Existing values are copied byte-for-byte, never rewritten.
    Extra keys you added are kept, after the template keys.
  * Body: removes the old template query/button blocks and helper lines,
    then rebuilds the new layout and drops your own text into the matching
    section (Life story, Education, Logs, Controversies, Quotes, Career...).
    Any custom code blocks, headings or text are kept in their section.
  * Safety check: every non-template line of the old note must appear in
    the new note, otherwise the note is SKIPPED and left untouched.
  * Queries become embeds of People.base views (put People.base anywhere in
    the vault). Tasks stay one Dataview TASK query, since Bases can't
    read tasks inside notes.
  * Safe to run more than once, including on notes the earlier version updated.
"""

import argparse
import datetime as dt
import os
import re
import sys
import zipfile
from pathlib import Path

PEOPLE_DIR = Path("3. Permanent notes") / "Important people"
LOG_FILE = Path("toolkit") / "automation-log.md"

FM_ORDER = [
    "Person", "Date", "Date_of_Birth", "Date_of_Death", "Country of_Birth",
    "Country_of_Residence", "Job", "Email", "Link", "Number", "Company",
    "Related", "Grouping", "tags", "aliases", "Status", "Uplink",
]
FM_DEFAULTS = {
    "tags": ["tags:", "  - People🙍"],
    "Status": ["Status: 🟥"],
    "Uplink": ["Uplink:", '  - "[[Important people]]"'],
}

# ---------------------------------------------------------------- blocks ---
BLOCK_LAST_MEETUP = '''```dataview
TABLE WITHOUT ID
	file.link AS "Contact Note",
	file.day + ": **" + T + " days**" AS "Last Contact"
FROM [[]]
WHERE file.day AND file.path != this.file.path
FLATTEN (date(today) - file.day).days AS T
SORT file.day DESC
LIMIT 1
```'''

DESC_TASKS = "Any task that links to this note, or names them (file name or any alias) in its text."
BLOCK_TASKS = '''```dataview
TASK
WHERE file.path != this.file.path
	AND (
		contains(outlinks, this.file.link)
		OR icontains(text, this.file.name)
		OR any(map(filter(default(this.file.aliases, []), (x) => x AND length(string(x)) > 2), (a) => icontains(text, a)))
	)
GROUP BY file.link AS filename
SORT filename DESC
```'''

DESC_LOGS = "Plain list items (not tasks), e.g. `- 14:00 coffee with [[Name]]` in a daily note or log."
BLOCK_LOGS = '''```dataview
TABLE WITHOUT ID
	L.text AS "Entry",
	file.link AS "Note"
FLATTEN file.lists AS L
WHERE file.path != this.file.path
	AND !L.task
	AND (
		contains(L.outlinks, this.file.link)
		OR icontains(L.text, this.file.name)
		OR any(map(filter(default(this.file.aliases, []), (x) => x AND length(string(x)) > 2), (a) => icontains(L.text, a)))
	)
SORT default(file.day, file.ctime) DESC
```'''

BLOCK_AUTHORSHIP = '''```dataview
TABLE author, dateformat(date_read, "dd-MM-yyyy") AS "Date Read", rating, ("![|100](" + cover + ")") AS Cover, tags, Status
WHERE contains(Authors, this.file.link)
	OR contains(Teacher, this.file.link)
```'''

DESC_MEETINGS = "Every note where this person is in `Participants` (as a link, plain name or alias)."
BLOCK_MEETINGS = '''```dataview
TABLE WITHOUT ID
	file.link AS "Meeting",
	Date,
	Participants,
	Summary
WHERE Participants
	AND file.path != this.file.path
	AND (
		contains(flat(list(Participants)), this.file.link)
		OR icontains(string(Participants), this.file.name)
		OR any(map(filter(default(this.file.aliases, []), (x) => x AND length(string(x)) > 2), (a) => icontains(string(Participants), a)))
	)
SORT Date DESC
```'''

DESC_RELATED = "Notes that have this person in their `Uplink`."
BLOCK_RELATED = '''```dataview
TABLE WITHOUT ID
	file.link AS "Note",
	Date,
	tags
WHERE contains(flat(list(Uplink)), this.file.link)
	AND file.path != this.file.path
SORT Date DESC
```'''

BLOCK_EMBED = '''```meta-bind-embed
[[metabindPeoplebutton]]
```'''

BLOCK_BUTTON = '''```meta-bind-button
label: Log Person
icon: ""
style: default
class: ""
cssStyle: ""
backgroundImage: ""
tooltip: ""
id: PeopleLog
hidden: true
actions:
  - type: command
    command: quickadd:choice:e718273d-c2ae-4662-b766-8f9534700537
```'''

DESC_OPEN_TASKS_OLD = "Log lines and tasks that mention this person (Bases can't read lines inside notes, so this one stays Dataview)."
DESC_LINES = "Tasks and their subtasks from every note that links to this person (in the text or the properties)."
BLOCK_LINES = '''```dataview
TASK
FROM [[]]
WHERE file.path != this.file.path
	AND !parent
GROUP BY file.link AS Note
SORT Note DESC
```'''

DESC_LOGLINES = "Log lines from daily notes that link to this person (e.g. the ones the Person log script adds)."
BLOCK_LOGLINES = '''```dataview
TABLE WITHOUT ID
	file.link AS "Day",
	L.text AS "Log"
FROM [[]] AND "5. Calendar"
FLATTEN file.lists AS L
WHERE !L.task
	AND contains(L.outlinks, this.file.link)
SORT file.name DESC
```'''

DESC_COMBINED_OLD = "Tasks (from any note) and daily-note log lines that link to this person."
DESC_COMBINED = "Open tasks (from any note) and daily-note log lines that link to this person."
BLOCK_COMBINED = '''```dataview
TABLE WITHOUT ID
	choice(L.task, "⬜", "📝") AS " ",
	L.text AS "Entry",
	L.children.text AS "Subtasks",
	file.link AS "Note"
FROM [[]]
FLATTEN file.lists AS L
WHERE file.path != this.file.path
	AND contains(L.outlinks, this.file.link)
	AND ((L.task AND !L.completed) OR (!L.task AND contains(file.path, "5. Calendar")))
SORT default(file.day, file.ctime) DESC
```'''

BASE = "People.base"


def embed(view):
    return f"![[{BASE}#{view}]]"


DEFAULT_QUOTE = '> [!quote] Quote\n> "insert content"'

TEMPLATE_DESCRIPTIONS = {DESC_TASKS, DESC_LOGS, DESC_MEETINGS, DESC_RELATED, DESC_LINES, DESC_OPEN_TASKS_OLD, DESC_LOGLINES, DESC_COMBINED, DESC_COMBINED_OLD}

# Section labels found in old or new notes -> section key
LABELS = {
    "life story": "life",
    "education": "education",
    "logs": "logs",
    "last time meetup": "logs",
    "general logs of meetups": "logs",
    "query of all the logs": "logs",
    "tasks mentioning this person": "logs",
    "log entries mentioning this person": "logs",
    "last contact": "logs",
    "daily logs": "logs",
    "log lines & tasks": "logs",
    "tasks": "logs",
    "log lines": "logs",
    "logs & tasks": "logs",
    "timeline": "timeline",
    "controversies": "controversies",
    "quotes": "quotes",
    "quote": "quotes",
    "career": "career",
    "career highlights": "highlights",
    "expertise": "expertise",
    "key projects or work": "projects",
    "authorship": "authorship",
    "meetings or related notes": "meetings",
    "meetings": "meetings",
    "related notes": "related",
}


def is_template_block(lang, body):
    """True if a fenced block is one of the old/new template blocks."""
    b = body.lower()
    lang = lang.lower()
    if lang == "meta-bind-embed" and "metabindpeoplebutton" in b:
        return True
    if lang == "meta-bind-button" and "peoplelog" in b:
        return True
    if lang != "dataview":
        return False
    return (
        "last contact" in b
        or (b.lstrip().startswith("task") and "this.file.name" in b)
        or (b.lstrip().startswith("task") and "from [[]]" in b and "!parent" in b)
        or ("date_read" in b and "authors" in b)
        or ("participants" in b and "summary" in b)
        or ("file.lists" in b and "l.text" in b)
        or "list(uplink)" in b
    )


def match_label(line):
    """Return (section_key, rest_text) if line is a section label, else None."""
    s = line.strip()
    if not s or s.startswith(">") or s.startswith("-") or s.startswith("|"):
        return None
    s = s.lstrip("#").strip()

    def clean(x):
        return x.replace("**", "").replace("__", "").strip().lower()

    if ":" in s:
        idx = s.index(":")
        key = clean(s[:idx])
        rest = s[idx + 1:].strip()
        for mark in ("**", "__"):
            if rest.startswith(mark):
                rest = rest[len(mark):].strip()
        if key in LABELS:
            return LABELS[key], rest
        return None
    key = clean(s)
    if key in LABELS:
        return LABELS[key], ""
    return None


# ----------------------------------------------------------- frontmatter ---
FM_RE = re.compile(r"\A---[ \t]*\n(.*?)\n---[ \t]*(?:\n|\Z)", re.S)
KEY_RE = re.compile(r"^([^\s#\-][^:]*?):(?:\s|$)")


def parse_fm(fm):
    pre, blocks = [], []
    for line in fm.split("\n"):
        m = KEY_RE.match(line)
        if m:
            blocks.append([m.group(1), [line]])
        elif blocks:
            blocks[-1][1].append(line)
        else:
            pre.append(line)
    return pre, blocks


def rebuild_fm(fm):
    pre, blocks = parse_fm(fm)
    by_key = {}
    for k, lines in blocks:
        by_key.setdefault(k, lines)
    out = list(pre)
    used = set()
    for k in FM_ORDER:
        if k in by_key:
            out.extend(by_key[k])
            used.add(k)
        else:
            out.extend(FM_DEFAULTS.get(k, [f"{k}:"]))
    seen_extra = set()
    for k, lines in blocks:
        if k in used:
            if k in seen_extra:  # duplicate key: keep it rather than lose it
                out.extend(lines)
            seen_extra.add(k)
            continue
        out.extend(lines)
    return "\n".join(out)


def is_person_note(fm):
    _, blocks = parse_fm(fm)
    keys = {k for k, _ in blocks}
    return "Person" in keys or "People🙍" in fm


# ------------------------------------------------------------------ body ---
def parse_body(body):
    """Split the body into preamble + sections, dropping template parts.
    Returns (sections dict, content_lines list) where content_lines are the
    user's lines that must survive."""
    sections = {"pre": []}
    order = []
    cur = "pre"
    must_keep = []
    lines = body.split("\n")
    i = 0
    while i < len(lines):
        line = lines[i]
        fence = re.match(r"^\s*(```+|~~~+)\s*([\w\-]*)", line)
        if fence:
            marker, lang = fence.group(1), fence.group(2)
            j = i + 1
            while j < len(lines) and not lines[j].strip().startswith(marker):
                j += 1
            block = lines[i:j + 1]
            inner = "\n".join(lines[i + 1:j])
            if not is_template_block(lang, inner):
                sections.setdefault(cur, []).extend(block)
                must_keep.extend(l for l in block if l.strip())
            i = j + 1
            continue

        stripped = line.strip()
        if ("tp.file.move" in stripped or stripped in TEMPLATE_DESCRIPTIONS
                or stripped.startswith("![[People.base#")):
            i += 1
            continue

        lab = match_label(line)
        if lab:
            key, rest = lab
            cur = key
            sections.setdefault(cur, [])
            if key not in order:
                order.append(key)
            if rest:
                sections[cur].append(rest)
                must_keep.append(rest)
            i += 1
            continue

        sections.setdefault(cur, []).append(line)
        if stripped:
            must_keep.append(line)
        i += 1
    return sections, must_keep


def trim(lines):
    lines = list(lines)
    while lines and not lines[0].strip():
        lines.pop(0)
    while lines and not lines[-1].strip():
        lines.pop()
    return "\n".join(lines)


def inline_field(label, lines):
    text = trim(lines)
    if not text:
        return f"**{label}:**"
    if "\n" not in text:
        return f"**{label}:** {text}"
    return f"**{label}:**\n{text}"


def build_body(sections):
    S = lambda k: trim(sections.get(k, []))
    parts = []

    def add(*chunks):
        for c in chunks:
            if c:
                parts.append(c)

    add(S("pre"))
    add("## Life story", S("life"), inline_field("Education", sections.get("education", [])))
    add("## Logs", S("logs"), BLOCK_EMBED)
    add("### Last contact", embed("Last contact"))
    add("### Daily logs", embed("Daily logs"))
    add("### Logs & tasks", DESC_COMBINED, BLOCK_COMBINED)
    add("## Meetings", S("meetings"), embed("Meetings"))
    add("## Controversies", S("controversies"))
    add("## Quotes", S("quotes") or DEFAULT_QUOTE)
    add("## Career", S("career"),
        inline_field("Career Highlights", sections.get("highlights", [])) + "\n"
        + inline_field("Expertise", sections.get("expertise", [])) + "\n"
        + inline_field("Key Projects or Work", sections.get("projects", [])))
    add("### Authorship", S("authorship"), embed("Authorship"))
    add("## Related notes", S("related"), embed("Related notes"))
    add("## Timeline", S("timeline"), embed("Timeline"))
    add(BLOCK_BUTTON)
    return "\n\n".join(parts) + "\n"


# --------------------------------------------------------------- per file ---
def transform(text):
    """Return (new_text, status). status: 'changed', 'same', or 'skip: why'."""
    crlf = "\r\n" in text
    t = text.replace("\r\n", "\n")
    if t.startswith("\ufeff"):
        t = t[1:]
    m = FM_RE.match(t)
    if not m:
        return None, "skip: no frontmatter"
    fm, body = m.group(1), t[m.end():]
    if not is_person_note(fm):
        return None, "skip: not a person note"

    new_fm = rebuild_fm(fm)
    sections, must_keep = parse_body(body)
    new_body = build_body(sections)

    # Safety check: no user content may be lost.
    fm_lines = [l for l in fm.split("\n") if l.strip()]
    for l in fm_lines:
        if l not in new_fm.split("\n"):
            return None, "skip: frontmatter check failed"
    for l in must_keep:
        if l.strip() not in new_body:
            return None, "skip: content check failed"

    out = f"---\n{new_fm}\n---\n\n{new_body}"
    if crlf:
        out = out.replace("\n", "\r\n")
    if out == text:
        return out, "same"
    return out, "changed"


def template_text():
    fm = rebuild_fm(
        "Person: <% tp.file.title %>\n"
        'Date: <% tp.date.now("YYYY-MM-DDTHH:mm") %>'
    )
    body = build_body({"pre": ["<% tp.file.title %>.", '"insert picture"']})
    return (f"---\n{fm}\n---\n\n{body}\n"
            '<%await tp.file.move("3. Permanent notes/Important people/" + tp.file.title) %>\n')


# ------------------------------------------------------------------- .env ---
def load_env():
    """Read KEY=VALUE lines from a .env next to this script (or in the
    current folder) into os.environ. Real environment variables win."""
    for env in (Path(__file__).resolve().parent / ".env", Path.cwd() / ".env"):
        if not env.is_file():
            continue
        for line in env.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            k = k.strip().removeprefix("export ").strip()
            v = v.strip().strip('"').strip("'")
            os.environ.setdefault(k, v)
        break


def find_vault():
    """Walk up from this script's folder to the first folder with .obsidian,
    e.g. Life/.ai-commands/scripts/ -> Life/."""
    here = Path(__file__).resolve().parent
    for d in (here, *here.parents):
        if (d / ".obsidian").is_dir():
            return str(d)
    return None


# ------------------------------------------------------------------- main ---
def main():
    load_env()
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--vault", default=os.environ.get("VAULT_PATH") or find_vault(),
                    help="Path to the Life vault root (default: VAULT_PATH in .env, "
                         "else the vault this script sits in, e.g. .ai-commands/scripts/)")
    ap.add_argument("--apply", action="store_true", help="Write changes (default: dry run)")
    ap.add_argument("--show", help="Print the new version of this one note (by file name) and exit")
    ap.add_argument("--template", default=os.environ.get("PERSON_TEMPLATE") or None,
                    help="Also overwrite this template file with the new template, on --apply "
                         "(default: PERSON_TEMPLATE in .env)")
    args = ap.parse_args()

    if not args.vault:
        sys.exit("No vault found. Put this script inside the vault (e.g. .ai-commands/scripts/), "
                 "set VAULT_PATH in a .env next to it, or pass --vault.")
    vault = Path(args.vault).expanduser()
    folder = vault / PEOPLE_DIR
    if not folder.is_dir():
        sys.exit(f"Folder not found: {folder}")

    files = sorted(p for p in folder.rglob("*.md") if not p.name.startswith("."))

    if args.show:
        target = [p for p in files if p.stem == args.show or p.name == args.show]
        if not target:
            sys.exit(f"No note named {args.show!r} in the people folder.")
        new, status = transform(target[0].read_text(encoding="utf-8"))
        print(f"[{status}]\n")
        if new:
            print(new)
        return

    results = []
    for p in files:
        try:
            text = p.read_text(encoding="utf-8")
        except Exception as e:
            results.append((p, None, f"skip: could not read ({e.__class__.__name__})"))
            continue
        new, status = transform(text)
        results.append((p, new, status))

    changed = [r for r in results if r[2] == "changed"]
    same = [r for r in results if r[2] == "same"]
    skipped = [r for r in results if r[2].startswith("skip")]

    print(f"Notes found:      {len(results)}")
    print(f"Would update:     {len(changed)}" if not args.apply else f"Updated:          {len(changed)}")
    print(f"Already up to date: {len(same)}")
    print(f"Skipped:          {len(skipped)}")
    for p, _, s in skipped:
        print(f"   - {p.relative_to(folder)}  ({s})")

    if not args.apply:
        print("\nDry run only. Nothing was written. Add --apply to make the changes.")
        return

    stamp = dt.datetime.now().strftime("%Y%m%d-%H%M%S")
    backup = Path.home() / f"people-notes-backup-{stamp}.zip"
    with zipfile.ZipFile(backup, "w", zipfile.ZIP_DEFLATED) as z:
        for p in files:
            z.write(p, p.relative_to(vault))
        if args.template and Path(args.template).is_file():
            z.write(args.template, "TEMPLATE_" + Path(args.template).name)
    print(f"\nBackup written to {backup}")

    for p, new, _ in changed:
        with open(p, "w", encoding="utf-8", newline="") as f:
            f.write(new)

    if args.template:
        tp = Path(args.template)
        with open(tp, "w", encoding="utf-8", newline="") as f:
            f.write(template_text())
        print(f"Template written to {tp}")

    log = vault / LOG_FILE
    if log.parent.is_dir():
        entry = (
            f"\n## {dt.datetime.now().strftime('%Y-%m-%d %H:%M')} - Person notes restructure\n"
            f"- **Files**: `3. Permanent notes/Important people/` ({len(changed)} notes updated, "
            f"{len(same)} unchanged, {len(skipped)} skipped)"
            + (f", template `{Path(args.template).name}`" if args.template else "") + "\n"
            "- **Action**: restructured to new Person template layout (update_people_notes.py)\n"
            "- **Changes**: frontmatter reordered and missing keys added (values untouched); "
            "old queries replaced with People.base view embeds + one Dataview for log lines/tasks; "
            "own content moved into matching sections\n"
            "- **Status**: unchanged\n"
            f"- **Backup**: {backup.name}\n"
        )
        with open(log, "a", encoding="utf-8") as f:
            f.write(entry)
        print(f"Logged to {LOG_FILE}")


if __name__ == "__main__":
    main()
