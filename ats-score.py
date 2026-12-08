#!/usr/bin/env python3
"""Score the generated CV PDFs against ten ATS tests, from the PDF bytes.

Each test has a pass criterion and a weight; the total is 100. Nothing is
rounded up: a test either meets its criterion or it does not.
"""
import difflib, json, re, subprocess, sys, os

MONTHS = "January February March April May June July August September October November December".split()
MON_RE = r"(?:" + "|".join(MONTHS) + r")\s+\d{4}"

def sh(cmd):
    return subprocess.run(cmd, capture_output=True, text=True).stdout

def info(pdf):
    out = sh(["pdfinfo", pdf])
    d = {}
    for line in out.splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            d[k.strip()] = v.strip()
    return d

def text(pdf, layout=True):
    cmd = ["pdftotext"] + (["-layout"] if layout else []) + [pdf, "-"]
    return sh(cmd)

def images(pdf):
    out = sh(["pdfimages", "-list", pdf])
    rows = [l for l in out.splitlines()[2:] if l.strip()]
    return len(rows)

def fonts(pdf):
    out = sh(["pdffonts", pdf])
    rows = [l for l in out.splitlines()[2:] if l.strip()]
    bad = []
    for r in rows:
        cols = r.split()
        # last-but-one column is "emb"; a Type 3 font means glyphs are drawn as shapes
        if "Type 3" in r or re.search(r"\sno\s+", r):
            bad.append(r)
    return rows, bad

def word_boxes(pdf):
    """Return list of (page, y, x0, x1) for each line-ish cluster, from -bbox-layout."""
    out = sh(["pdftotext", "-bbox-layout", pdf, "-"])
    lines = []
    for m in re.finditer(r'<line xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</line>', out, re.S):
        x0, y0, x1, y1, inner = m.groups()
        words = re.findall(r'xMin="([\d.]+)"[^>]*>([^<]*)</word>', inner)
        if not words:
            continue
        lines.append({
            "y": float(y0), "x0": float(x0), "x1": float(x1),
            "words": [(float(wx), wt) for wx, wt in words],
        })
    return lines

def column_check(lines, page_width=595.0):
    """A line is multi-column if it has a horizontal gap wider than 20% of the page."""
    bad = 0
    for ln in lines:
        ws = sorted(ln["words"])
        for (x_a, _), (x_b, _) in zip(ws, ws[1:]):
            if x_b - x_a > 0.2 * page_width:
                bad += 1
                break
    return bad

KEYWORDS = {
    "shopify-operations": ["shopify","catalog","inventory","pricing","product page","listing","noon","salla","orders","store operations","bot","fraud"],
    "gcc-market-entry": ["gcc","uae","ksa","saudi","carrier","logistics","last-mile","fulfilment","supplier","negotiat","rate","shipment"],
    "customer-experience": ["customer","experience","support","sla","escalation","crm","ticketing","complaint","response","team","supervis"],
    "social-media-moderation": ["social media","moderation","community","whatsapp","instagram","facebook","response","comment","reservation","de-escalat"],
    "event-operations": ["event","operations","volunteer","logistics","coordination","registration","vip","on-ground","festival","stakeholder"],
    "content-marketing": ["content","copywriting","editorial","campaign","social","listing","account","onboarding","research","reporting"],
    "cv-general": ["shopify","gcc","logistics","customer experience","event operations","content","negotiat","subscriptions","team","crm"],
}


MONTH_FULL = {"jan": "January", "feb": "February", "mar": "March", "apr": "April",
              "may": "May", "jun": "June", "jul": "July", "aug": "August",
              "sep": "September", "oct": "October", "nov": "November", "dec": "December"}

def full_date(s):
    """The generator prints full month names; compare against the same form."""
    return re.sub(r"\b(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\b",
                  lambda m: MONTH_FULL[m.group(1).lower()], str(s))

RANGE = r"(?:(?:" + "|".join(MONTHS) + r")\s+)?\d{4}(?:\s*[-\u2013]\s*(?:(?:" + "|".join(MONTHS) + r")\s+)?\d{4}|\s*[-\u2013]\s*[Pp]resent)?"
DATE_RE = RANGE + r"(?:\s*;\s*" + RANGE + r")*"

HEADINGS = ["SUMMARY", "SKILLS", "KEY ACHIEVEMENTS", "EXPERIENCE", "TOOLS", "EDUCATION", "CERTIFICATIONS"]

def experience_slice(layout_text):
    """From the EXPERIENCE heading line to the next heading line, as one line.

    Matching the heading as a whole line matters: 'Customer Experience' in a
    headline is not the section.
    """
    lines = [l.strip() for l in layout_text.splitlines()]
    try:
        start = lines.index("EXPERIENCE")
    except ValueError:
        return None
    end = len(lines)
    for i in range(start + 1, len(lines)):
        if lines[i] in HEADINGS:
            end = i
            break
    return re.sub(r"\s+", " ", " ".join(lines[start:end]))


HEADS_REQUIRED = ["SUMMARY", "SKILLS", "KEY ACHIEVEMENTS", "EXPERIENCE", "EDUCATION", "CERTIFICATIONS"]

def heading_of(line):
    """The canonical heading a line is, if it is one. 'CERTIFICATIONS & AWARDS' is CERTIFICATIONS."""
    up = line.strip().upper()
    for h in HEADINGS:
        if up == h or up.startswith(h + " ") or up.startswith(h + " &"):
            return h
    return None

def sections(layout_text):
    """Map each heading to the text that follows it, up to the next heading."""
    out, current = {}, None
    for raw in layout_text.splitlines():
        line = raw.strip()
        h = heading_of(line)
        if h:
            current = h
            out[current] = []
        elif current:
            out[current].append(line)
    return {k: re.sub(r"\s+", " ", " ".join(v)).strip() for k, v in out.items()}

def duplicated_blocks(secs, n=100):
    """Report section pairs sharing one run of 100+ identical characters.

    100 characters is longer than any honest repeat (an award name, a company
    name, a job title); it only matches a sentence or paragraph printed twice.
    """
    names = [k for k in secs if secs[k]]
    found = []
    for i in range(len(names)):
        for j in range(i + 1, len(names)):
            a, b = secs[names[i]], secs[names[j]]
            m = difflib.SequenceMatcher(None, a, b).find_longest_match(0, len(a), 0, len(b))
            if m.size >= n:
                found.append("%s / %s (%d chars)" % (names[i], names[j], m.size))
    return found


MONTH_NUM = {}
for _i, _name in enumerate(MONTHS):
    MONTH_NUM[_name.lower()] = _i + 1
    MONTH_NUM[_name[:3].lower()] = _i + 1

def start_key(when):
    """Sortable (year, month) for the start of a date line."""
    w = str(when).replace("\u2013", "-")
    first = w.split(";")[0].strip()
    head = re.split(r"\s+-\s+", first)[0].strip()
    m = re.match(r"(?:([A-Za-z]+)\s+)?(\d{4})", head)
    if not m:
        return (0, 1)
    mon = m.group(1)
    month = MONTH_NUM.get(mon.lower(), 1) if mon else 1
    return (int(m.group(2)), month)

def score(pdf, slug, name, email, phone, roles):
    t_layout = text(pdf, True)
    t_plain = text(pdf, False)
    flat = re.sub(r"\s+", " ", re.sub(r"-\s*\n\s*", "-", t_layout))
    meta = info(pdf)
    pages = int(meta.get("Pages", "0"))
    size = os.path.getsize(pdf)
    boxes = word_boxes(pdf)
    results = []

    # 1. text extractable and in order (15)
    # The name must be the first thing on page one, and the experience section
    # must read role, organisation, date, for every role, in the order written.
    exp = experience_slice(t_layout)
    order_ok = exp is not None
    bad_order = []
    if order_ok:
        pos = -1
        for r in roles:
            for piece in [r["role"], r["org"], full_date(r.get("when", ""))]:
                p = exp.find(re.sub(r"\s+", " ", piece)) if piece else -1
                if p == -1 or p < pos:
                    order_ok = False
                    bad_order.append(r["role"])
                    break
                pos = p
    first = flat.find(name)
    # reverse-chronological: each role starts no later than the one before it
    keys = [start_key(r.get("when", "")) for r in roles]
    chrono_ok = all(keys[i] >= keys[i + 1] for i in range(len(keys) - 1))
    ok1 = order_ok and chrono_ok and first >= 0 and first < 120 and len(flat) > 1200
    note1 = "name at char %d, %d roles in order" % (first, len(roles))
    if not order_ok:
        note1 = "out of order or missing: " + ", ".join(bad_order)
    elif not chrono_ok:
        note1 = "roles are not reverse-chronological: " + ", ".join(
            "%s (%s)" % (r["role"], r.get("when", "")) for r in roles)
    results.append(("Text extractable, in reading order, newest role first", 15, ok1, note1))

    # 2. no text rendered as an image (10)
    n_img = images(pdf)
    results.append(("No text rendered as an image", 10, n_img == 0, "%d embedded images" % n_img))

    # 3. single column, no tables/text boxes (10)
    gaps = column_check(boxes)
    results.append(("Single column, no side-by-side blocks", 10, gaps == 0, "%d lines with a column gap" % gaps))

    # 4. standard headings, every section filled, nothing duplicated (10)
    # A parser that meets the same paragraph under two headings reads it twice,
    # and a heading over an empty section is a broken section.
    secs = sections(t_layout)
    missing = [h for h in HEADS_REQUIRED if h not in secs or not secs[h].strip()]
    dups = duplicated_blocks(secs)
    ok4 = not missing and not dups
    note = []
    if missing:
        note.append("missing or empty: " + ", ".join(missing))
    if dups:
        note.append("same text under two headings: " + "; ".join(dups))
    results.append(("Standard headings, sections filled, no duplication", 10, ok4,
                    ", ".join(note) if note else "6 headings, each with its own text"))

    # 5. every role carries a machine-readable date, on its own line (15)
    # A date is readable when it is a month and year or a bare year, alone or as
    # the start of a range ending in another date or in "Present". The date must
    # sit right after the organisation, not buried in a bullet.
    bad_dates = []
    for r in roles:
        when = re.sub(r"\s+", " ", full_date(r.get("when", ""))).strip()
        if not when or not re.fullmatch(DATE_RE, when, re.I):
            bad_dates.append(r["role"] + " (not a date: %r)" % when)
            continue
        org = re.sub(r"\s+", " ", r["org"])
        if exp is None:
            bad_dates.append(r["role"] + " (no experience section)")
            continue
        j = exp.find(org)
        tail = exp[j + len(org):j + len(org) + 120] if j != -1 else ""
        if when not in tail:
            bad_dates.append(r["role"] + " (date not next to the role)")
    results.append(("Every role has a parseable date on its own line", 15, not bad_dates,
                    "unparsed: " + (", ".join(bad_dates) if bad_dates else "none")))

    # 6. contact details extract as email, phone, URL (10)
    ok6 = bool(re.search(r"[\w.+-]+@[\w-]+\.[\w.]+", flat)) and bool(re.search(r"\+?\d[\d\s]{8,}", flat)) and bool(re.search(r"linkedin\.com/\S+", flat))
    results.append(("Contact details extract as email, phone, URL", 10, ok6, "email/phone/linkedin found" if ok6 else "one is missing"))

    # 7. no contact block repeated as a running header or footer (5)
    # A parser that drops headers and footers loses whatever repeats there, and
    # one that keeps them duplicates it. The email, phone and profile link must
    # appear exactly once each, in the body of the first page.
    p1 = text(pdf, True).split("\f")[0] if pages > 1 else t_layout
    crit = {"email": email, "phone": phone, "profile link": "linkedin.com"}
    bad7 = []
    for label, value in crit.items():
        if flat.count(value) != 1:
            bad7.append("%s appears %d times" % (label, flat.count(value)))
        elif pages > 1 and value not in p1:
            bad7.append("%s not on page 1" % label)
    ok7 = not bad7
    results.append(("No contact block repeated as header or footer", 5, ok7,
                    ", ".join(bad7) if bad7 else "each appears once, in the body"))

    # 8. keyword coverage against the target role (10)
    kws = KEYWORDS.get(slug, [])
    low = flat.lower()
    hit = [k for k in kws if k.lower() in low]
    cov = len(hit) / len(kws) if kws else 1
    ok8 = cov >= 0.8
    results.append(("Keyword coverage for the target role", 10, ok8, "%d/%d keywords (%.0f%%)" % (len(hit), len(kws), cov * 100)))

    # 9. file size and page count within limits (5)
    ok9 = pages <= 2 and size <= 300_000 and size >= 8_000
    results.append(("Page count and file size within limits", 5, ok9, "%d pages, %d KB" % (pages, size // 1024)))

    # 10. no glyph or encoding corruption (10)
    corrupt = []
    if "\ufffd" in flat:
        corrupt.append("replacement characters")
    if re.search(r"[\ue000-\uf8ff]", flat):
        corrupt.append("private-use glyphs")
    if re.search(r"Ã[\x80-\xbf]|â€", flat):
        corrupt.append("mojibake")
    if "  " in t_plain and len(re.findall(r"\w\s{4,}\w", t_plain)) > 3:
        corrupt.append("wide gaps inside words")
    results.append(("No glyph or encoding corruption", 10, not corrupt, ", ".join(corrupt) if corrupt else "clean"))

    total = sum(w for _, w, ok, _ in results if ok)
    return total, results

def main():
    data = json.load(open("/downloads/site/cv.json"))
    general = json.load(open("/downloads/site/cv-general.json"))
    cvs = dict(data["cvs"]); cvs["cv-general"] = general
    name, email, phone = data["meta"]["name"], data["meta"]["email"], data["meta"]["phone"]
    rows = []
    for slug, cv in cvs.items():
        pdf = "/tmp/live/%s.pdf" % slug
        total, results = score(pdf, slug, name, email, phone, cv["roles"])
        rows.append((slug, total, results))
    print("%-28s %s" % ("file", "score"))
    for slug, total, _ in rows:
        print("%-28s %d/100 %s" % (slug, total, "" if total >= 90 else "<-- below 90"))
    detail = [r for r in rows if r[0] == (sys.argv[1] if len(sys.argv) > 1 else "customer-experience")][0]
    print("\nper-test breakdown for %s:" % detail[0])
    for label, weight, ok, note in detail[2]:
        print("  [%s] %2d pts  %-46s %s" % ("PASS" if ok else "FAIL", weight if ok else 0, label, note))
    print("\ntotal %d/100" % detail[1])
    return 0 if all(r[1] >= 90 for r in rows) else 1

if __name__ == "__main__":
    sys.exit(main())
