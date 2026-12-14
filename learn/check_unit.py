#!/usr/bin/env python3
"""Check a unit file before any of it is sent. A unit that fails is not taught.

    python3 learn/check_unit.py learn/units/code/01-*.md     # one or more files; exit 1 on any failure

Unit format v3 (docs/research/structures/INTEGRATED.md section 2.3; the six audits of 2026-09-25):
- '## Step: <name>' blocks in teaching order. Each Key has 'Kind: show|try|scored|close'.
  show = worked example or explanation (I do), never scored, Key lists 'New:' ideas (at most 3);
  try = guided practice (we do), unscored, aimed at about 80% right;
  scored = independent item (you do), listed in the header 'scored:', Key has 'Score:';
  close = his one-line rule.
- The first step is a show; every scored step comes after at least one show AND one try; the last is close.
- '## Help: <step name>': a prepared second worked example on a new surface for when he is stuck (at least one).
- '## Retry' (after a miss, new surface) and '## Cold' (7 days later): scored, each with 'Score:'; either may
  continue in '## Retry 2', '## Cold 2' ... so it holds enough items to be a fair measure (about 10 marked parts).
- Lettered options need per-option feedback ('Wrong options:' / 'Feedback if'), no absolute-word lures, and a
  scored item with options gives part of its marks for the reason. ScaleDojo quotes stay under 15 words; a
  ScaleDojo strong answer ('Pair:' in the Key) comes only after he wrote his own ('Writes first'), unless the Key
  says 'Pair use: worked example'. Optional 'outside: <course> <level>' names the lab used after mastery
  (docs/research/curricula/scaledojo-method-reconciliation.md section 8d).
- Optional header 'floor: <step>=<min>, ...': a scored step that must reach its minimum for a pass
  (e.g. evaluation: most real failures caught), on top of the mean.
- Every step body (code included) is at most 2600 characters; any code block has a '**How this ... works'
  block (C48); every step ends '**Your answer.**'.
- Econ skills (numbers, evidence, reasoning, judgement; docs/research/econ/structures/INTEGRATED-ECON.md):
  the skill's step list (STEPS) appears among the '## Step:' names in that order (other show/try steps may sit
  between them); no recall step inside a unit; a numbers 'Build both columns' table has blank column headers
  (he names the columns). Header 'records: <DB id>, ...' lets numbers come from the econ database: a record
  with status verified gives the numbers of its sourced, dated, labelled, non-Wikipedia claims (a case or failure
  record also those of its own .md, .A.md and .B.md files, Wikipedia lines excluded); any other record
  gives only the figures listed for it in facts.md "DB figures re-opened" (source opened, date, codebook label).
- Numbers come from listed runs or verified facts.md rows (exact quotes of sources allowed; scenario facts on
  a line starting 'given:'); no spelled-out numbers; code blocks appear in listed programs (code skill);
  ```output lines appear in runs; at least one card, number/code cards with a second surface.
"""
import json
import os
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT / "scripts"))
ASK = "**Your answer.**"
SKILLS = ("code", "llm", "production", "evaluation", "design", "numbers", "evidence", "reasoning", "judgement")
STEPS = {                                        # econ step lists, INTEGRATED-ECON.md section 1, in order
    "numbers": ["The story", "Direction and size", "Build both columns", "Check", "Break-even", "What it shows",
                "Compare", "Close"],
    "evidence": ["Who wrote it", "Warm-up labels", "Label the batch", "Check", "One odd number", "What's missing", "Close"],
    "reasoning": ["The situation", "Your call", "Your chain", "Check", "Change one fact", "What it proves", "Close"],
    "judgement": ["The job", "Read the packet", "Your call", "What could go wrong", "Reveal", "Change one fact", "Pair",
                  "Close"],
}
CODEBOOK = {"OBSERVED", "REPORTED", "RULING", "ESTIMATE", "FORECAST", "ASSUMPTION", "CALCULATED", "INFERENCE",
            "HYPOTHESIS", "OPINION"}                     # the evidence-label codebook decided 2026-12-13
DB = Path(os.environ.get("FAIZ_ECON_DB", Path.home() / "Econ & Finance Skill Development/Econ_Commercial_Intelligence_DB"))
DB_SECTION = "## DB figures re-opened"
KINDS = ("show", "try", "scored", "close")
MAX_NEW = 3                                      # new ideas per show step (Rosenshine small steps; his A11)
MAX_BODY = 2600                                  # characters per message, code included (his B8; eval audit F23)
UNIT_WORDS = r"(?i)(?:\d[\d,.]*\s*|\b(?:PKR|USD|INR|Rs|US)\s*|\$\s*)(?:thousand|million|billion)\b"   # '903 million', 'PKR million': a unit, not a spelled number
NUMBER_WORDS = r"\b(eleven|twelve|thirteen|fourteen|fifteen|sixteen|seventeen|eighteen|nineteen|twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety|hundred|thousand|million|billion)\b"


def header(text):
    h = dict(re.findall(r"(?m)^(\w[\w ]*):\s*(.*)$", text.split("\n## ", 1)[0]))
    for k in ("sources", "runs", "code", "scored", "records"):
        h[k] = [x.strip() for x in h.get(k, "").split(",") if x.strip()]
    return h


def steps(text):
    """[(name, body, key)] for every '## Step: name' block, then 'Help: X', 'Retry' and 'Cold' blocks by name."""
    out = []
    for block in re.split(r"(?m)^## ", text)[1:]:
        head, _, rest = block.partition("\n")
        head = head.strip()
        if head.startswith(("Step: ", "Help: ")) or re.fullmatch(r"(Cold|Retry)( \d+)?", head):
            body, _, key = rest.partition("### Key")
            out.append((head[6:].strip() if head.startswith("Step: ") else head, body.strip(), key.strip()))
    return out


def kind(key):
    m = re.search(r"(?m)^Kind:\s*(\w+)", key)
    return m.group(1).lower() if m else None


def is_extra(name):
    """Blocks outside the teaching order: sent only when needed (stuck, missed, 7 days later)."""
    return bool(re.fullmatch(r"(Cold|Retry)( \d+)?", name)) or name.startswith("Help: ")


def cards(text):
    block = text.split("## Cards", 1)[1] if "## Cards" in text else ""
    return re.findall(r"(?m)^- (Q: .+ \| A: .+)$", block)


def numbers(text):
    return {n.rstrip(".,").replace(",", "") for n in re.findall(r"(?<![\w.])\d[\d,]*(?:\.\d+)?", text)}


def facts_numbers():
    """Numbers from verified rows of facts.md (rows marked 'unverified' do not count; DB figures count only per record)."""
    text = (HERE / "facts.md").read_text().split(DB_SECTION, 1)[0]
    return numbers("\n".join(l for l in text.splitlines() if "unverified" not in l.lower()))


def tier4(s):
    return bool(re.search(r"wikipedia\.org|youtube\.com|youtu\.be", str(s), flags=re.I))


def record_numbers(rid):
    """(numbers, problem) for one DB record id (INTEGRATED-ECON 7: sourced, dated, labelled, not Tier 4)."""
    rows, facts = [], (HERE / "facts.md").read_text()
    for line in (facts.split(DB_SECTION, 1)[1] if DB_SECTION in facts else "").splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) >= 7 and cells[0] == rid:            # Record | Figure | Value | Label | Source | As of | Re-opened
            ok = (cells[3] in CODEBOOK and re.search(r"https?://", cells[4]) and not tier4(cells[4]) and cells[5]
                  and re.fullmatch(r"\d{4}-\d{2}-\d{2}", cells[6]))
            if ok:
                rows.append(line)
    found = numbers("\n".join(rows))
    status, rec = None, next(iter([*DB.glob(f"*/{rid}.json"), *DB.glob(f"*/*/{rid}.json")]), None)
    for f in ([] if rec else DB.glob("*/*.jsonl")):     # one record per line (business models, bridges)
        rec = next((json.loads(l) for l in f.read_text(errors="ignore").splitlines() if f'"{rid}"' in l[:200]), None)
        if rec:
            break
    rec = rec or next(iter(DB.glob(f"*/*/{rid}.md")), None)
    if rec is None and not rows:
        return set(), f"record {rid}: not found in the econ database ({DB}) and no re-opened figures listed in facts.md"
    sib = []                                             # a verified record's own .md, .A.md, .B.md (cases, failures)
    if isinstance(rec, Path) and rec.suffix == ".json":
        sib = [rec.with_name(f"{rid}{x}.md") for x in ("", ".A", ".B")]
        rec = json.loads(rec.read_text())
    if isinstance(rec, dict):
        status = str(rec.get("status", "")).lower()
        if status == "verified":
            def walk(o):
                if isinstance(o, dict):
                    url = o.get("source_url") or o.get("url")
                    if url and not tier4(url) and str(o.get("evidence_label", "")).upper() in CODEBOOK and \
                            any(k in o for k in ("data_date", "date", "as_of")):
                        found.update(numbers(json.dumps(o)))
                    for v in o.values():
                        walk(v)
                elif isinstance(o, list):
                    for v in o:
                        walk(v)
            walk(rec)
            for f in (f for f in sib if f.exists()):
                found.update(numbers("\n".join(l for l in f.read_text(errors="ignore").splitlines() if not tier4(l))))
    elif isinstance(rec, Path):
        head = rec.read_text(errors="ignore")[:600]
        m = re.search(r"(?mi)^\**status\**:?\**\s*(.*)$", head)
        status = (m.group(1).lower() if m else "")
        if re.match(r"verified\b", status):
            found.update(numbers("\n".join(l for l in rec.read_text(errors="ignore").splitlines() if not tier4(l))))
    if not found:
        return set(), f"record {rid}: status '{status}' is not verified and no re-opened figure for it is listed in facts.md '{DB_SECTION}'"
    return found, None


def check_numbers(where, text, known, sources_text):
    out = []
    prose = re.sub(r"(?ms)^```(\w*)\n.*?^```", lambda m: m.group(0) if m.group(1) == "output" else " ", text)  # code: checked against programs
    for line in prose.splitlines():
        if re.match(r"\s*(- |> )?(given:|suppose\b)", line, flags=re.I):   # a stated hypothetical, not a fact
            continue
        if re.search(NUMBER_WORDS, re.sub(UNIT_WORDS, " ", line), flags=re.I):
            out.append(f"{where}: spelled-out number in '{line.strip()[:60]}' (write it as digits, traced)")
        quoted = " ".join(q for q in re.findall(r'"([^"]{8,})"|“([^”]{8,})”', line) for q in q if q)
        for n in numbers(line):
            if n in known or re.fullmatch(r"\d", n):
                continue
            if n in numbers(quoted) and any(q.strip() and q.strip() in sources_text
                                            for q in re.findall(r'"([^"]{8,})"', line)):
                continue
            out.append(f"{where}: number {n} is not in a listed run or verified facts.md row "
                       f"(or an exact quotation from a source; a made-up scenario number goes on a line starting 'Suppose')")
    return out


def problems(path):
    path = Path(path)
    text = path.read_text()
    h = header(text)
    out = []
    skill = h.get("skill")
    try:
        level = int(h.get("level", "1"))
    except ValueError:
        return ["'level:' must be a whole number"]
    if skill not in SKILLS:
        return [f"unknown skill '{skill}'"]
    all_steps = steps(text)
    order = [(n, kind(k)) for n, b, k in all_steps if not is_extra(n)]
    names = [n for n, _ in order]
    if not order:
        return ["no '## Step:' blocks"]
    placement = path.parent.name == "placement"         # econ placement set: six first-step items, AI-off, no teaching
    if placement and (len(order) != 6 or any(k != "scored" for _, k in order)):
        out.append("a placement set is exactly six scored first-step items (business-numbers.md section 2)")
    if skill in STEPS and not placement:                 # econ: the skill's own step list, in order
        got = [n for n in names if n in STEPS[skill]]
        if got != STEPS[skill]:
            out.append(f"{skill} steps must include, in this order: {STEPS[skill]}; found {got}")
        if any(re.match(r"(?i)recall", n) for n in names):
            out.append("no recall step inside a unit: recall lives in the one shared queue (INTEGRATED-ECON 3.1)")
        for n, b, k in all_steps:
            if skill == "numbers" and n == "Build both columns":
                for hdr in re.findall(r"(?m)^\|(.*)\|[ \t]*\n\|[ \t]*:?-", b):
                    if any(c.strip() for c in hdr.split("|")[1:]):
                        out.append("step 'Build both columns': the table's column headers must be blank (he names the two states)")
    for n, k in order:
        if k not in KINDS:
            out.append(f"step '{n}': its Key needs 'Kind: show|try|scored|close' (got {k})")
    if order[0][1] != "show" and not placement:
        out.append(f"the first step must be a show (explain and show before asking); got '{order[0][0]}' ({order[0][1]})")
    if order[-1][1] != "close" and not placement:
        out.append(f"the last step must be the close; got '{order[-1][0]}'")
    seen = set()
    for n, k in order:
        if k == "scored" and not {"show", "try"} <= seen and not placement:
            out.append(f"scored step '{n}' comes before at least one show and one try (I do, we do, then you do)")
        seen.add(k)
    marked = [n for n, k in order if k == "scored"]
    if not h["scored"] or sorted(h["scored"]) != sorted(marked):
        out.append(f"'scored:' must list exactly the steps with Kind: scored {marked}; got {h['scored']}")
    for n, b, k in all_steps:
        if kind(k) == "show" and not is_extra(n):
            m = re.search(r"(?m)^New:\s*(.*)$", k)
            new = [x for x in (re.split(r"[,;/]| and ", m.group(1)) if m else []) if x.strip() and x.strip() != "-"]
            if not m or not new:
                out.append(f"show step '{n}': its Key needs a 'New:' line naming the new ideas it teaches (1 to {MAX_NEW})")
            elif len(new) > MAX_NEW:
                out.append(f"show step '{n}' adds {len(new)} new ideas, max {MAX_NEW}: split it")
            if len(b) < 400:
                out.append(f"show step '{n}' is {len(b)} characters: a worked example or explanation needs at least 400")
        if kind(k) in ("try", "scored") and not is_extra(n):
            for label in ("Two options:", "Worked answer:"):
                if not re.search(r"(?m)^" + label, k):
                    out.append(f"step '{n}': its Key needs a prepared '{label}' line (stuck order, never improvised)")
        if kind(k) == "try":
            rows = re.findall(r"(?m)^\|(?!\s*-).*\|\s*$", b)[1:]          # table rows under the header
            blanks = sum(1 for r in rows for c in r.strip().strip("|").split("|") if re.fullmatch(r"\s*(\?|_+)?\s*", c))
            if blanks > 6:
                out.append(f"try step '{n}' has {blanks} blank table cells, max 6 (fade: the last rows only)")
        if kind(k) in ("try", "scored") or re.fullmatch(r"(Cold|Retry)( \d+)?", n):   # ScaleDojo method reconciliation 8d
            opts = re.findall(r"(?m)^\s*(?:[-*]\s*)?\(?[A-D][.)]\s+(.+)$", b)
            if len(opts) >= 2:
                if not re.search(r"(?m)^(Wrong options:|Feedback if)", k):
                    out.append(f"step '{n}' offers lettered options: its Key needs 'Wrong options:' or 'Feedback if' lines (feedback per option)")
                if (kind(k) == "scored" or not kind(k)) and not re.search(r"(?mi)^Score:.*reason", k):
                    out.append(f"scored step '{n}' has options: its Score line must give part of the marks for the reason")
                for o in opts:
                    lures = re.findall(r"(?i)\b(always|never|every single|guarantees?|no matter|regardless|entirely|at all)\b", o)
                    if len(lures) >= 2:
                        out.append(f"step '{n}': option '{o[:40]}' is an absolute-word lure (two or more of always/never/...)")
            if re.search(r"(?m)^Pair:", k) and not re.search(r"(?m)^Pair use: worked example", k):
                tag = re.search(r"(?m)^Pair:\s*(.*)$", k).group(1).strip()
                earlier = [kk for nn, bb, kk in all_steps[:[x[0] for x in all_steps].index(n)]
                           if kind(kk) in ("try", "scored") and f"Pair: {tag}" in kk and "Writes first" in kk]
                if "strong answer" in b.lower() and not earlier:
                    out.append(f"step '{n}' shows a strong answer before he wrote his own (an earlier try/scored step with 'Pair: {tag}' and 'Writes first')")
        i = b.find("**How this")
        if i >= 0 and len(b[i:].replace(ASK, "")) < 200:
            out.append(f"step '{n}': the '**How this ... works' block is too short to read the code line by line")
    for extra in ("Retry", "Cold"):
        if not placement and extra not in [n for n, _, _ in all_steps]:
            out.append(f"missing '## {extra}' item (new surface, same kind; scored with a 'Score:' line)")
    helps = [n for n, _, _ in all_steps if n.startswith("Help: ")]
    if not helps and not placement:
        out.append("no '## Help: <step name>' block (a prepared second worked example for when he is stuck)")
    for hname in helps:
        if hname[6:] not in names:
            out.append(f"'{hname}' names a step that does not exist")
    measured, sources_text = "", ""
    sd_text = ""
    for part in ("runs", "sources", "code"):
        for rel in h[part]:
            f = HERE / rel if (HERE / rel).exists() else ROOT / rel
            if not f.exists():
                out.append(f"listed file not found: {rel}")
            elif part == "runs":
                raw = f.read_text(errors="ignore")
                try:
                    if not json.loads(raw).get("command"):
                        out.append(f"run {rel} does not record the command that produced it")
                except ValueError:
                    out.append(f"run {rel} is not valid JSON")
                measured += raw.replace("\\n", "\n").replace("\\t", "\t")   # JSON escapes hid line-start numbers
            elif part == "sources":
                sources_text += re.sub(r"\s+", " ", f.read_text(errors="ignore"))
                if "scaledojo" in str(f).lower():
                    sd_text += re.sub(r"\s+", " ", f.read_text(errors="ignore")).lower()
    programs = ""
    for rel in h["code"]:
        base = HERE / rel
        for f in ([base] if base.is_file() else sorted(base.rglob("*.py")) if base.exists() else []):
            programs += f.read_text(errors="ignore")
    known = numbers(measured) | facts_numbers()
    for rid in h["records"]:
        got, err = record_numbers(rid)
        known |= got
        if err:
            out.append(err)
    try:
        from check_lesson_script import glossary
        taught, watch = glossary()
    except Exception as e:
        return [f"glossary unavailable ({e}); fix docs/glossary.md or scripts/check_lesson_script.py"]

    def jargon_problems(body):
        """A watchlist word not yet taught must be explained AFTER it in the same sentence."""
        plain = re.sub(r"```.*?```|`[^`]*`", " ", body, flags=re.S).lower()
        errs = []
        for term in watch:
            if term in taught:
                continue
            m = re.search(r"(?<![a-z])" + re.escape(term) + r"(?![a-z])", plain)
            if not m:
                continue
            rest = re.split(r"(?<=[.!?])\s", plain[m.end():], maxsplit=1)[0]
            if not re.match(r"\s*(\(|,? (which |that )?(means|is called|is a|is an|is the|are the|, meaning)\b|:)", rest):
                errs.append(f"'{term}' is not taught yet and is not explained right after it (in brackets or 'means ...')")
        return errs
    for name, body, key in all_steps:
        where = f"step '{name}'"
        if not body.rstrip().endswith(ASK):
            out.append(f"{where} must end with {ASK}")
        if len(key) < 20 or re.fullmatch(r"(?i)\s*(tbd|todo|\.\.\.)\s*", key):
            out.append(f"{where} has no real ### Key")
        if (kind(key) == "scored" or re.fullmatch(r"(Cold|Retry)( \d+)?", name)) and not re.search(r"(?m)^Score:", key):
            out.append(f"{where} is scored, so its Key needs a line starting 'Score:' (how to mark it)")
        if len(body) > MAX_BODY:
            out.append(f"{where} is {len(body)} characters with code, max {MAX_BODY}: split it")
        if re.search(r"```(python|sql)", body) and "**How this" not in body:
            out.append(f"{where} shows code without a '**How this code works' explanation (C48)")
        if re.search(r"(?m)^\s*(- )?given:", body):
            out.append(f"{where}: 'given:' is a checker tag for the Key; in the text he reads, name the source instead")
        out += [f"{where}: {j}" for j in jargon_problems(body)]
        out += check_numbers(where, body, known, sources_text)
        out += check_numbers(f"{where} Key", key, known, sources_text)
        for code in re.findall(r"```(\w*)\n(.*?)```", body, flags=re.S):
            lang, block = code
            if lang == "output":
                missing = [l for l in block.strip().splitlines() if l.strip() and l.strip() not in measured]
                if missing:
                    out.append(f"{where}: output line not in a listed run: '{missing[0][:50]}'")
            elif skill == "code":
                lines = [l.strip() for l in block.strip().splitlines() if l.strip() and not l.strip().startswith("#")]
                absent = [l for l in lines if l not in programs]
                if absent:
                    out.append(f"{where}: code line not in the listed programs: '{absent[0][:50]}'")
    for q in re.findall(r'"([^"\n]{40,})"|“([^”\n]{40,})”', text):          # licence: ScaleDojo quotes under 15 words
        q = re.sub(r"\s+", " ", (q[0] or q[1])).strip().lower()
        if sd_text and len(q.split()) >= 15 and q in sd_text:
            out.append(f"quote of {len(q.split())} words from ScaleDojo: keep quotes under 15 words or paraphrase ('{q[:40]}')")
    if h.get("outside"):
        try:
            labs = json.loads((ROOT / "private/scaledojo/scaledojo_paid.json").read_text()).get("labs", {})
            if h["outside"].split()[0].lower() not in json.dumps(labs).lower()[:10**7]:
                out.append(f"'outside: {h['outside']}' does not name a ScaleDojo lab")
        except FileNotFoundError:
            pass
    cs = cards(text)
    if not cs and not placement:
        out.append("no card in '## Cards' ('- Q: ... | A: ...', variants joined by ' || ')")
    for c in cs:
        out += check_numbers("card", c, known, sources_text)
        if re.search(r"\d|`", c) and " || " not in c:      # INTEGRATED 2.1: never the same surface
            out.append(f"card with a number or code needs a second variant (' || Q: ... | A: ...'): '{c[:50]}'")
    return out


def main(paths):
    bad = 0
    for p in paths:
        try:
            errs = problems(p)
        except Exception as e:
            errs = [f"checker error: {type(e).__name__}: {e}"]
        print(("PASS  " if not errs else "FAIL  ") + str(p))
        for e in errs:
            print("      " + e)
        bad += bool(errs)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
