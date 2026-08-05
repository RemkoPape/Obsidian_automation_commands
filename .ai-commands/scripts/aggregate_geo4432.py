import re
import os
from collections import Counter, defaultdict
from datetime import datetime

BASE = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
ROOTS = [
    os.path.join(BASE, "4. Individual Source", "Lectures"),
    os.path.join(BASE, "4. Individual Source", "FIeldwork"),
    os.path.join(BASE, "3. Permanent notes", "Class assignments"),
    os.path.join(BASE, "2.ProjectNotes"),
]
OUTPUT = os.path.join(BASE, "Random dump folder", "Course Study", "GEO4432 - Outgoing Links Index.md")
LOG = os.path.join(BASE, "toolkit", "automation-log.md")
COURSE = "GEO4432 - The Surface Energy Balance in Cold Environments"
COURSE_LINK = f"[[{COURSE}]]"
EXCLUDE_PATTERNS = [
    'master', 'thesis', 'presentation', 'report', '.pdf', 'pdf', 'oral exam', 'exam', 'application',
    'peer assessment', 'slides', 'dataset', 'data', 'fieldwork overview', 'fieldwork summary', 'project proposal', 'presentation day'
]
WIKILINK_RE = re.compile(r'(?<!\!)\[\[([^\]]+)\]\]')

# Gather files
files = []
for root in ROOTS:
    if os.path.isdir(root):
        for dirpath, dirnames, filenames in os.walk(root):
            for fn in filenames:
                if fn.lower().endswith('.md'):
                    files.append(os.path.join(dirpath, fn))

files = sorted(set(files))

# Extract links
raw_links = []
provenance = defaultdict(set)
for f in files:
    try:
        with open(f, 'r', encoding='utf-8') as fh:
            text = fh.read()
    except Exception:
        continue
    for m in WIKILINK_RE.findall(text):
        raw = m.strip()
        # Skip embeds handled by negative lookbehind already
        target = raw.split('|',1)[0].split('#',1)[0].strip()
        raw_links.append((target, raw, f))
        provenance[target].add(f)

# Normalize and count with exclusion
counts = Counter()
excluded = Counter()
excluded_prov = defaultdict(set)
all_targets = set()

for target, raw, src in raw_links:
    norm = target
    all_targets.add(norm)
    low = norm.lower()
    is_person = (" " in norm) and all(part and part[0].isupper() for part in norm.split())
    if any(pat in low for pat in EXCLUDE_PATTERNS) and not is_person:
        excluded[norm] += 1
        excluded_prov[norm].add(src)
    else:
        counts[norm] += 1

# Unresolved: check whether there is a file matching target name
name_to_path = {}
for dirpath, dirnames, filenames in os.walk(BASE):
    for fn in filenames:
        if fn.lower().endswith('.md'):
            name_to_path[fn[:-3]] = os.path.join(dirpath, fn)

unresolved = {}
for t in counts:
    if t not in name_to_path and f"{t}.md" not in [os.path.basename(p) for p in name_to_path.values()]:
        unresolved[t] = counts[t]

# Sort rankings
ranking = sorted(counts.items(), key=lambda x: (-x[1], x[0].lower()))

# Build output
now = datetime.now().strftime('%Y-%m-%d %H:%M')
meta_date = datetime.now().strftime('%Y-%m-%dT%H:%M')

lines = []
lines.append('---')
lines.append('Type: courseReview')
lines.append(f'Course: "[[{COURSE}]]"')
lines.append('source_folder: multiple')
lines.append(f'Date: {meta_date}')
lines.append('Status: 🟧')
lines.append('tags:')
lines.append('  - Overviews👁️')
lines.append('Uplink:')
lines.append('  - "[[Oral Exam Surface energy balance]]"')
lines.append('---')
lines.append(f'# GEO4432 - Outgoing Links Index')
lines.append('')
lines.append('## Scan Metadata')
lines.append(f'- Date: {now}')
lines.append(f'- Course: [[{COURSE}]]')
lines.append(f'- Source notes scanned: {len(files)}')
lines.append(f'- Raw inline wikilink occurrences: {len(raw_links)}')
lines.append(f'- Raw unique normalized targets: {len(all_targets)}')
lines.append(f'- Excluded administrative/file targets: {sum(excluded.values())}')
lines.append(f'- Counted occurrences after exclusion: {sum(counts.values())}')
lines.append(f'- Unique normalized targets after exclusion: {len(counts)}')
lines.append(f'- Unresolved targets after exclusion: {len(unresolved)}')
lines.append('')
lines.append('## Top Linked Concepts (Filtered)')
for i, (t,c) in enumerate(ranking[:20], start=1):
    lines.append(f'{i}. [[{t}]] - {c}')
lines.append('')
lines.append('## Full Frequency Ranking (Filtered)')
for t,c in ranking:
    lines.append(f'- [[{t}]] - {c}')
lines.append('')
lines.append('## Unresolved Targets (after exclusion)')
for t,c in sorted(unresolved.items(), key=lambda x:(-x[1], x[0].lower())):
    lines.append(f'- [[{t}]] - {c}')
lines.append('')
lines.append('## Link Provenance (Filtered)')
for t,c in ranking:
    lines.append(f'### [[{t}]]')
    for src in sorted(provenance.get(t, [])):
        rel = os.path.relpath(src, BASE).replace('\\','/')
        lines.append(f'- [[{t}]] ({rel})')
    lines.append('')

# write output
os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
with open(OUTPUT, 'w', encoding='utf-8') as fh:
    fh.write('\n'.join(lines))

# append log
log_lines = []
log_lines.append('\n### {} - /aggregate-course-links (rescan)'.format(datetime.now().strftime('%H:%M')))
log_lines.append('\n**File:** [[GEO4432 - Outgoing Links Index]]')
log_lines.append('**Action:** Rescanned source notes and updated aggregation')
log_lines.append(f'**Changes:**')
log_lines.append(f'- Scanned {len(files)} source notes')
log_lines.append(f'- Counted {len(raw_links)} inline wikilink occurrences')
log_lines.append(f'- Ranked {len(counts)} unique normalized link targets')
log_lines.append(f'- Wrote aggregation note to [[Random dump folder/Course Study/GEO4432 - Outgoing Links Index]]')
log_lines.append(f'**Scope:** default roots')
with open(LOG, 'a', encoding='utf-8') as fh:
    fh.write('\n'.join(log_lines))

print('Done')
