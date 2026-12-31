"""Recalculate the Zafent chart from public, anonymized observations. No network access."""
import argparse
import csv
import hashlib
from collections import Counter
from pathlib import Path

BASE = Path(__file__).resolve().parent
CSV = BASE / "observations.csv"
FIGURE = BASE / "contact-options.svg"
DIGEST = "938410d48de7652a01c95adb47a0bffed658ccfabc46365e5c1dea76b3faf7d2"
MARKETS = {"US": "United States", "UK": "United Kingdom", "CA": "Canada", "AU": "Australia"}
FLAGS = "call_link dual_form email_link sms_link free_offer emergency round_clock".split()


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read_rows():
    with CSV.open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        require(reader.fieldnames == ["row_id", "market"] + FLAGS, "Unexpected columns")
        rows = list(reader)
    require(Counter(r["market"] for r in rows) == {k: 500 for k in MARKETS}, "Sample sizes differ")
    ids = set()
    for r in rows:
        require(None not in r and all(r[f] in ("0", "1") for f in FLAGS), "Unexpected observation")
        key = r["row_id"]
        prefix = "ZR" if r["market"] == "US" else r["market"]
        require(key.startswith(prefix) and len(key) == 5 and key[2:].isdigit()
                and 1 <= int(key[2:]) <= 500 and key not in ids, "Invalid or repeated ID")
        ids.add(key)
    # A checkout on Windows may have changed the line endings of the published CSV.
    raw = CSV.read_bytes()
    normalized = raw.replace(b"\r\n", b"\n").replace(b"\n", b"\r\n")
    require(any(hashlib.sha256(b).hexdigest() == DIGEST for b in (raw, normalized)),
            "CSV differs from the 28 December 2026 snapshot")
    return rows


def summarize(rows):
    counts = Counter((r["call_link"], r["dual_form"]) for r in rows)
    return (counts["1", "1"], counts["1", "0"], counts["0", "1"], counts["0", "0"])


def written_options(rows):
    eligible = [r for r in rows if r["call_link"] == "1" and r["dual_form"] == "0"]
    any_link = sum(r["email_link"] == "1" or r["sms_link"] == "1" for r in eligible)
    return len(eligible), any_link, len(eligible) - any_link


def chart(groups):
    both, call, form, neither = groups["All"]
    n = both + call
    out = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="736" viewBox="0 0 1200 736" role="img" aria-labelledby="t d">',
        '<title id="t">How often did a roofing homepage offer both a call link and a form?</title>',
        f'<desc id="d">Of {n:,} homepages with a call link, {call} lacked a detected form with phone and email fields in initial HTML. Each market sample contains 500 pages.</desc>',
        '<rect width="1200" height="736" fill="#fbfaf5"/>',
        '<g font-family="Arial, Helvetica, sans-serif" fill="#08383b">',
    ]
    def label(x, y, value, size=20, color="#08383b", weight=400, anchor="start"):
        out.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}" fill="{color}">{value}</text>')

    label(48, 52, "ZAFENT   /   ROOFING WEBSITE STUDY                                   28 DEC 2026", 18, "#346264", 700)
    label(48, 116, "Which homepages offered a call link and a form?", 43, weight=700)
    label(48, 159, f"Of {n:,} pages with a call link, {call} ({call/n:.1%}) had no matching form in the initial HTML.", 25)
    colors = ["#104f50", "#ff924d", "#cfdfdc"]
    for x, color, title in zip((48, 425, 849), colors, ("Call link + matching form", "Call link, no matching form", "No call link")):
        out.append(f'<rect x="{x}" y="206" width="19" height="19" rx="3" fill="{color}"/>')
        label(x+29, 222, title, 21, weight=700)
    for i, (code, market) in enumerate(MARKETS.items()):
        y = 263 + 76*i
        a, b, c, d = groups[code]
        label(48, y+34, market, 23, weight=700)
        x = 275
        for num, fill, ink in zip((a, b, c+d), colors, ("white", "#102e32", "#102e32")):
            width = num*1.73
            out.append(f'<rect x="{x:.2f}" y="{y}" width="{width:.2f}" height="53" fill="{fill}"/>')
            label(f"{x+width/2:.2f}", y+35, num, 22, ink, 700, "middle")
            x += width
    label(48, 599, "Each bar represents 500 sampled homepages. A matching form has phone and email fields.", 21)
    label(48, 636, "Widgets may load later. Sampling differed by market. The counts cannot establish response rates.", 20)
    label(48, 697, "Source   Zafent Research     /     zafent.com/research/roofing-websites-by-country/", 20, "#346264", 700)
    return "\n".join(out + ["</g>", "</svg>", ""])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="Regenerate the chart from the validated snapshot")
    args = parser.parse_args()
    rows = read_rows()
    groups = {k: summarize([r for r in rows if r["market"] == k]) for k in MARKETS}
    groups["All"] = summarize(rows)
    print("Market   Both   Call without form   Form without call   Neither")
    for k, (a, b, c, d) in groups.items():
        print(f"{k:6} {a:6} {b:19} {c:19} {d:9}")
    require(groups["All"] == (769, 920, 90, 221), "Published cross-tab did not reproduce")
    a, b, _, _ = groups["All"]
    print(f"Among pages with phone links: {b}/{a+b} = {b/(a+b):.1%} lacked a matching form")
    print(f"Among all pages: {b}/{len(rows)} = {b/len(rows):.1%} had a phone link and no matching form")
    expected = {"US": (242, 105, 137), "UK": (244, 166, 78), "CA": (235, 138, 97),
                "AU": (199, 114, 85), "All": (920, 523, 397)}
    print("Market  Call without form  Email or SMS  Neither  Neither share")
    for code, check in expected.items():
        sample = rows if code == "All" else [r for r in rows if r["market"] == code]
        n, linked, neither = written_options(sample)
        require((n, linked, neither) == check and n == groups[code][1],
                f"Written contact figures changed for {code}")
        print(f"{code:6} {n:18} {linked:13} {neither:8} {neither/n:13.1%}")
    gap = written_options(rows)[2]
    print(f"Call link without a matching form, email or SMS link: {gap}/{a+b} = {gap/(a+b):.1%} of call-linked pages")
    fig = chart(groups)
    if args.write:
        FIGURE.write_text(fig, encoding="utf-8")
    require(FIGURE.read_text(encoding="utf-8") == fig, "Chart did not reproduce")
    print("Verified CSV, market sizes, counts and SVG.")


if __name__ == "__main__":
    main()
