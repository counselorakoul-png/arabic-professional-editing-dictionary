#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
فاحص النص العربي المهني (arabic_lint)

يفحص نصاً عربياً بمدخلات قاموس تحرير النص العربي المهني، فيقرأ من ملف القاموس
كل صياغة حكمها «يُحذف» (و«يُراجع» عند الطلب)، ويطبق قواعد الشكل والبنية واللغة
من القسمين ب وج.

الاستخدام:
    python3 arabic_lint.py ملف.docx
    python3 arabic_lint.py ملف.md --all            # يشمل مدخلات «يُراجع»
    python3 arabic_lint.py ملف.txt --json          # تقرير بصيغة JSON
    python3 arabic_lint.py ملف.txt --dict DICTIONARY.md
    cat نص.txt | python3 arabic_lint.py -

الملفات المدعومة: .txt .md .html .docx
لا يحتاج إلى أي مكتبة خارجية. يعود برمز خروج 1 إذا وُجدت ملاحظة حكمها «يُحذف».
"""
import argparse
import html
import json
import os
import re
import sys
import zipfile

# ---------------------------------------------------------------- تطبيع النص

DIACRITICS = re.compile(r"[ً-ْٰ]")
TATWEEL = "ـ"


def normalize(s: str) -> str:
    s = DIACRITICS.sub("", s).replace(TATWEEL, "")
    s = re.sub("[أإآ]", "ا", s)
    s = s.replace("ى", "ي").replace("ؤ", "و").replace("ئ", "ي")
    return s


# ---------------------------------------------------------------- قراءة الملفات

def read_text(path: str) -> str:
    if path == "-":
        return sys.stdin.read()
    ext = os.path.splitext(path)[1].lower()
    if ext == ".docx":
        with zipfile.ZipFile(path) as z:
            xml = z.read("word/document.xml").decode("utf-8")
        xml = re.sub(r"</w:p>", "\n", xml)
        xml = re.sub(r"<w:tab/>", "\t", xml)
        xml = re.sub(r"<w:br/>", "\n", xml)
        return html.unescape(re.sub(r"<[^>]+>", "", xml))
    with open(path, encoding="utf-8") as f:
        t = f.read()
    if ext in (".html", ".htm"):
        t = re.sub(r"<(script|style)[^>]*>.*?</\1>", "", t, flags=re.S | re.I)
        t = re.sub(r"<br\s*/?>|</p>|</li>|</h\d>|</div>|</td>", "\n", t, flags=re.I)
        t = html.unescape(re.sub(r"<[^>]+>", "", t))
    return t


# ---------------------------------------------------------------- قراءة القاموس

PHRASE_HEADERS = ("الصياغة محل المراجعة", "التعبير", "الترجمة الحرفية")
VERDICTS = {"يُحذف": "error", "يحذف": "error", "يُراجع": "warning", "يراجع": "warning"}


def find_dictionary(explicit=None):
    if explicit:
        return explicit
    here = os.path.dirname(os.path.abspath(__file__))
    for cand in ("../DICTIONARY.md", "../references/arabic-editing-dictionary.md",
                 "DICTIONARY.md", "arabic-editing-dictionary.md"):
        p = os.path.normpath(os.path.join(here, cand))
        if os.path.exists(p):
            return p
    sys.exit("لم أجد ملف القاموس. حدّده بالخيار --dict")


def cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def load_entries(dict_path):
    """يعيد قائمة المدخلات: النص، والصيغة المطبّعة، والحكم، والبديل، والقسم."""
    entries, section, header = [], "", None
    for line in open(dict_path, encoding="utf-8"):
        if line.startswith("### "):
            section = line[4:].strip()
            header = None
            continue
        if not line.strip().startswith("|"):
            header = None
            continue
        row = cells(line)
        if header is None:
            header = row
            continue
        if set("".join(row)) <= set("-: "):
            continue
        if header[0] not in PHRASE_HEADERS or header[-1] != "الحكم":
            continue
        verdict = VERDICTS.get(row[-1])
        if not verdict:
            continue
        alt = row[1] if len(row) > 2 else ""
        for variant in row[0].split("،"):
            v = variant.strip()
            contextual = "(" in v           # مثل: منظومة (بمعنى عام)
            v = re.sub(r"\(.*?\)", "", v)
            v = v.replace("...", "").replace("…", "").replace("؟", "").strip(" .«»\"")
            if not v or "[" in v or len(normalize(v)) < 4:
                continue
            entries.append({
                "phrase": v,
                "norm": normalize(v),
                "level": "warning" if contextual else verdict,
                "alternative": alt,
                "section": section,
            })
    # الأطول أولاً حتى لا تُكرر العبارة القصيرة داخل الطويلة
    entries.sort(key=lambda e: -len(e["norm"]))
    return entries


# ---------------------------------------------------------------- قواعد الشكل والبنية واللغة

AR = "؀-ۿ"
LET = "\u0621-\u063A\u0641-\u064A\u0671-\u06D3"  # الحروف وحدها دون علامات الترقيم
RULES = [
    # (المعرف، الحكم، النمط، الوصف، القسم)
    ("lis-bal", "error", re.compile(r"(ليس|ليست|ليسوا|لسنا|لا يقتصر|لا تقتصر)[^.؟!\n]{0,80}?\bبل\b"),
     "أسلوب «ليس… بل» أو «لا يقتصر… بل». اكتب الحكم مباشرة", "ب1"),
    ("colon-lead", "error", re.compile(rf"(^|[\n.؟!])\s*(?:[-*•]\s*)?(?:\*\*)?([{AR}\w«»]+(?:\s+[{AR}\w«»]+){{0,3}})(?:\*\*)?\s*:\s*[{AR}][^\n]{{12,}}"),
     "نقطتان بعد عبارة قصيرة لشرحها. اكتب الجملة كاملة بفعل أو بأداة ربط", "ب1"),
    ("bold-lead", "error", re.compile(r"^\s*(?:[-*•]|\d+[.)])\s*\*\*[^*\n]{1,60}\*\*"),
     "خط عريض في أول البند. ابدأ البند بجملته مباشرة", "ب1"),
    ("dash", "error", re.compile(rf"[{AR}]\s+[—–]\s+[{AR}]"),
     "شرطة طويلة تفصل جملة شارحة. اكتبهما جملتين أو اربطهما بالواو", "ب1"),
    ("question-heading", "warning", re.compile(r"^\s*#{1,6}\s+[^\n]*؟\s*$"),
     "عنوان بصيغة سؤال. يُقبل في الأسئلة الشائعة فقط", "ب1"),
    ("nahnu", "error", re.compile(rf"(?<![{LET}])[وف]?(نوصي|نقيس|نعمل على|نسعى|نؤمن|نضع بين أيديكم|نلتزم بـ?)(?![{LET}])"),
     "«نحن» الاستشارية. سمِّ الجهة المنفذة أو اكتب «التوصية أن...»", "ب1"),
    ("closings", "error", re.compile(r"(في الختام|باختصار شديد|بعبارة أخرى|والأهم من ذلك|خلاصة القول)"),
     "خاتمة جاهزة. اختم بالمطلوب أو بالقرار", "ب1"),
    ("exclaim", "warning", re.compile(r"!"),
     "علامة تعجب. لا تُستخدم في الوثائق ونصوص الواجهات", "د9"),
    ("latin-comma", "error", re.compile(rf"[{AR}]\s*,\s*[{AR}]"),
     "فاصلة إنجليزية. استخدم «،»", "ج4"),
    ("latin-question", "error", re.compile(rf"[{AR}]\s*\?"),
     "علامة استفهام إنجليزية. استخدم «؟»", "ج4"),
    ("latin-semicolon", "error", re.compile(rf"[{AR}]\s*;\s*[{AR}]"),
     "فاصلة منقوطة إنجليزية. استخدم «؛»", "ج4"),
    ("space-before-punct", "error", re.compile(rf"[{AR}]\s+[،؛؟.:](?!\.)"),
     "مسافة قبل علامة الترقيم", "ج4"),
    ("double-period", "error", re.compile(r"(?<!\.)\.\.(?!\.)"),
     "نقطتان متتاليتان", "ج4"),
    ("tanween", "error", re.compile(r"ًا"),
     "تنوين الفتح يُكتب على الحرف قبل الألف (شهراً)", "ج3"),
    ("tatweel", "error", re.compile(TATWEEL + "{2,}"),
     "تطويل في الكلمة", "ج3"),
    ("masool", "error", re.compile(r"مسئول"),
     "تُكتب «مسؤول»", "ج3"),
    ("passive-by", "warning", re.compile(r"(?:تم|تمت|يتم|تتم)\s[^.؟\n]{0,40}?من قِ?بل"),
     "مبني للمجهول مع «من قِبل». سمِّ الفاعل في أول الجملة", "أ10"),
]

# العدد والمعدود
NOUNS_SING = "يوم|شهر|سنة|ساعة|موظف|موظفة|إدارة|مرحلة|أسبوع|عام|نموذج|إجراء|طلب"
NOUNS_PLUR = "أيام|أشهر|شهور|سنوات|ساعات|موظفين|موظفون|إدارات|مراحل|أسابيع|أعوام|نماذج|إجراءات|طلبات"
NUM_RULES = [
    ("num-3-10", re.compile(rf"(?<![\d.])(?:[3-9]|10)\s+({NOUNS_SING})(?![{LET}])"),
     "العدد من 3 إلى 10 يأتي بعده المعدود جمعاً (5 أيام)"),
    ("num-11-99-plural", re.compile(rf"(?<![\d.])(?:1[1-9]|[2-9]\d)\s+({NOUNS_PLUR})(?![{LET}])"),
     "العدد من 11 إلى 99 يأتي بعده المعدود مفرداً منصوباً (30 يوماً)"),
    ("num-11-99-tanween", re.compile(rf"(?<![\d.])(?:1[1-9]|[2-9]\d)\s+(يوم|شهر|عام|موظف|أسبوع|طلب|نموذج|إجراء)(?![{AR}ً])"),
     "المعدود بعد 11 إلى 99 منصوب (30 يوماً، 12 شهراً)"),
]


def heavy_diacritics(line):
    letters = len(re.findall(rf"[{AR}]", line))
    marks = len(DIACRITICS.findall(line))
    return letters >= 20 and marks / letters > 0.3


# ---------------------------------------------------------------- الفحص

def boundary_ok(norm_line, start, end):
    before = norm_line[start - 1] if start > 0 else " "
    after = norm_line[end] if end < len(norm_line) else " "
    prefix_ok = not re.match(rf"[{LET}]", before) or (
        before in "وفبلك" and (start < 2 or not re.match(rf"[{LET}]", norm_line[start - 2])))
    if start >= 2 and norm_line[start - 2:start] == "ال" and (start < 3 or not re.match(rf"[{LET}]", norm_line[start - 3])):
        prefix_ok = True
    suffix_ok = not re.match(rf"[{LET}]", after) or after in "هاكيةن"
    return prefix_ok and suffix_ok


def lint(text, entries, include_review=False):
    findings = []
    for ln, line in enumerate(text.splitlines(), 1):
        if not line.strip():
            continue
        nline = normalize(line)
        taken = []
        for e in entries:
            if e["level"] == "warning" and not include_review:
                continue
            for m in re.finditer(re.escape(e["norm"]), nline):
                s, t = m.span()
                if any(s < b and t > a for a, b in taken) or not boundary_ok(nline, s, t):
                    continue
                if s > 0 and nline[s - 1] == "«":
                    continue  # ذكر العبارة بين علامتي تنصيص بوصفها مثالاً
                taken.append((s, t))
                findings.append({"line": ln, "level": e["level"], "rule": "dictionary",
                                 "match": e["phrase"], "section": e["section"],
                                 "message": "البديل: " + e["alternative"] if e["alternative"] else ""})
        for rid, level, rx, msg, sec in RULES:
            if level == "warning" and not include_review and rid not in ("question-heading",):
                continue
            for m in rx.finditer(line):
                if m.start() > 0 and line[m.start() - 1] == "«":
                    continue
                findings.append({"line": ln, "level": level, "rule": rid,
                                 "match": m.group(0).strip()[:60], "section": sec, "message": msg})
        for rid, rx, msg in NUM_RULES:
            for m in rx.finditer(line):
                findings.append({"line": ln, "level": "error", "rule": rid,
                                 "match": m.group(0), "section": "ج1", "message": msg})
        if heavy_diacritics(line):
            findings.append({"line": ln, "level": "error", "rule": "diacritics",
                             "match": line.strip()[:40], "section": "ب1",
                             "message": "تشكيل كثيف. شكّل الحرف عند اللبس فقط"})
    findings.sort(key=lambda f: (f["line"], f["level"] != "error"))
    return findings


def main():
    ap = argparse.ArgumentParser(description="فاحص النص العربي المهني")
    ap.add_argument("files", nargs="+", help="ملف أو أكثر، أو - للقراءة من الإدخال")
    ap.add_argument("--dict", help="مسار ملف القاموس")
    ap.add_argument("--all", action="store_true", help="يشمل مدخلات «يُراجع» والتنبيهات")
    ap.add_argument("--json", action="store_true", help="تقرير بصيغة JSON")
    a = ap.parse_args()

    entries = load_entries(find_dictionary(a.dict))
    report, errors = {}, 0
    for f in a.files:
        res = lint(read_text(f), entries, a.all)
        report[f] = res
        errors += sum(1 for r in res if r["level"] == "error")

    if a.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        label = {"error": "يُحذف", "warning": "يُراجع"}
        for f, res in report.items():
            print(f"\n{f}")
            if not res:
                print("  لا ملاحظات.")
            for r in res:
                extra = f" — {r['message']}" if r["message"] else ""
                print(f"  سطر {r['line']} [{label[r['level']]}] ({r['section']}) «{r['match']}»{extra}")
        warn = sum(1 for res in report.values() for r in res if r["level"] == "warning")
        print(f"\nالملاحظات التي حكمها «يُحذف» {errors}، والملاحظات للمراجعة {warn}. "
              f"وعدد مدخلات القاموس المحمّلة {len(entries)}.")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
