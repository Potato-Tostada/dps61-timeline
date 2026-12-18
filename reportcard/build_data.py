"""Build reportcard/data.json from rc_2002_2017.txt (and any later-year files added later).

Each measure: id, section, title, unit, kind ("pct", "num", "usd", "count"), and
series d (District 61) / s (Illinois) as [reportCardYear, value, dataYear].
"""
import json, re, os

HERE = os.path.dirname(os.path.abspath(__file__))

SECTIONS = [
    ("achievement", "Student achievement"),
    ("igap", "IGAP test scores, 1989 to 1994"),
    ("students", "Students"),
    ("environment", "Attendance, mobility and truancy"),
    ("outcomes", "Graduation and ACT"),
    ("classes", "Class size and instructional time"),
    ("staff", "Teachers and staff"),
    ("finance", "Finances"),
    ("kinder", "Kindergarten readiness"),
    ("discipline", "Discipline and advanced coursework"),
]

# id: (section, title, unit, kind, chart_group)
M = {
    "enroll": ("students", "Total enrollment", "", "count"),
    "white": ("students", "White students", "%", "pct"),
    "black": ("students", "Black students", "%", "pct"),
    "hisp": ("students", "Hispanic students", "%", "pct"),
    "asian": ("students", "Asian students", "%", "pct"),
    "native": ("students", "American Indian students", "%", "pct"),
    "pacific": ("students", "Native Hawaiian or Pacific Islander students", "%", "pct"),
    "multi": ("students", "Multiracial students", "%", "pct"),
    "lowinc": ("students", "Low-income students", "%", "pct"),
    "lep": ("students", "English learners (limited English proficient)", "%", "pct"),
    "iep": ("students", "Students with IEPs", "%", "pct"),
    "homeless": ("students", "Homeless students", "%", "pct"),
    "attend": ("environment", "Attendance rate", "%", "pct"),
    "mobility": ("environment", "Student mobility rate", "%", "pct"),
    "chronic": ("environment", "Chronic absenteeism rate", "%", "pct"),
    "truant": ("environment", "Chronic truancy rate", "%", "pct"),
    "truantN": ("environment", "Chronic truants (number of students)", "", "count"),
    "parent": ("environment", "Parental involvement (contact with parents)", "%", "pct"),
    "days": ("environment", "Days of instruction in the school year", "", "num"),
    "dropout": ("outcomes", "High school dropout rate", "%", "pct"),
    "grad": ("outcomes", "Graduation rate (4-year)", "%", "pct"),
    "grad5": ("outcomes", "Graduation rate (5-year)", "%", "pct"),
    "grad6": ("outcomes", "Graduation rate (6-year)", "%", "pct"),
    "onTrack": ("outcomes", "9th graders on track", "%", "pct"),
    "post12": ("outcomes", "Graduates enrolled in college within 12 months", "%", "pct"),
    "actC": ("outcomes", "ACT composite score", "", "num"),
    "actE": ("outcomes", "ACT English score", "", "num"),
    "actM": ("outcomes", "ACT math score", "", "num"),
    "actR": ("outcomes", "ACT reading score", "", "num"),
    "actS": ("outcomes", "ACT science score", "", "num"),
    "ready": ("outcomes", "Graduates ready for college coursework", "%", "pct"),
    "bmE": ("outcomes", "ACT college readiness benchmark met: English", "%", "pct"),
    "bmM": ("outcomes", "ACT college readiness benchmark met: math", "%", "pct"),
    "bmR": ("outcomes", "ACT college readiness benchmark met: reading", "%", "pct"),
    "bmS": ("outcomes", "ACT college readiness benchmark met: science", "%", "pct"),
    "bmAll": ("outcomes", "ACT college readiness benchmarks met: all four", "%", "pct"),
    "compR": ("achievement", "State tests composite: reading, meets or exceeds", "%", "pct"),
    "compM": ("achievement", "State tests composite: math, meets or exceeds", "%", "pct"),
    "csK": ("classes", "Average class size: kindergarten", "", "num"),
    "cs1": ("classes", "Average class size: grade 1", "", "num"),
    "cs2": ("classes", "Average class size: grade 2", "", "num"),
    "cs3": ("classes", "Average class size: grade 3", "", "num"),
    "cs4": ("classes", "Average class size: grade 4", "", "num"),
    "cs5": ("classes", "Average class size: grade 5", "", "num"),
    "cs6": ("classes", "Average class size: grade 6", "", "num"),
    "cs7": ("classes", "Average class size: grade 7", "", "num"),
    "cs8": ("classes", "Average class size: grade 8", "", "num"),
    "csHS": ("classes", "Average class size: high school", "", "num"),
    "csAll": ("classes", "Average class size: all grades", "", "num"),
    "minM3": ("classes", "Minutes per day, grade 3: math", "", "num"),
    "minS3": ("classes", "Minutes per day, grade 3: science", "", "num"),
    "minE3": ("classes", "Minutes per day, grade 3: English", "", "num"),
    "minSS3": ("classes", "Minutes per day, grade 3: social science", "", "num"),
    "minM6": ("classes", "Minutes per day, grade 6: math", "", "num"),
    "minS6": ("classes", "Minutes per day, grade 6: science", "", "num"),
    "minE6": ("classes", "Minutes per day, grade 6: English", "", "num"),
    "minSS6": ("classes", "Minutes per day, grade 6: social science", "", "num"),
    "minM8": ("classes", "Minutes per day, grade 8: math", "", "num"),
    "minS8": ("classes", "Minutes per day, grade 8: science", "", "num"),
    "minE8": ("classes", "Minutes per day, grade 8: English", "", "num"),
    "minSS8": ("classes", "Minutes per day, grade 8: social science", "", "num"),
    "tFTE": ("staff", "Teachers (full-time equivalent)", "", "count"),
    "tWhite": ("staff", "White teachers", "%", "pct"),
    "tBlack": ("staff", "Black teachers", "%", "pct"),
    "tHisp": ("staff", "Hispanic teachers", "%", "pct"),
    "tAsian": ("staff", "Asian teachers", "%", "pct"),
    "tMulti": ("staff", "Multiracial teachers", "%", "pct"),
    "tMale": ("staff", "Male teachers", "%", "pct"),
    "tFemale": ("staff", "Female teachers", "%", "pct"),
    "tExp": ("staff", "Average teaching experience (years)", "", "num"),
    "tBA": ("staff", "Teachers with a bachelor's degree", "%", "pct"),
    "tMA": ("staff", "Teachers with a master's degree or higher", "%", "pct"),
    "tRet": ("staff", "Teacher retention rate", "%", "pct"),
    "emerg": ("staff", "Teachers with emergency, provisional or short-term licenses", "%", "pct"),
    "notHQ": ("staff", "Classes not taught by highly qualified teachers", "%", "pct"),
    "salT": ("staff", "Average teacher salary", "", "usd"),
    "salA": ("staff", "Average administrator salary", "", "usd"),
    "ptrE": ("staff", "Pupil-teacher ratio: elementary", "", "num"),
    "ptrH": ("staff", "Pupil-teacher ratio: high school", "", "num"),
    "pcs": ("staff", "Pupil-certified staff ratio", "", "num"),
    "pad": ("staff", "Pupil-administrator ratio", "", "num"),
    "prin": ("staff", "Principal turnover (principals in the last six years)", "", "num"),
    "revTot": ("finance", "Total revenue", "", "usd"),
    "expTot": ("finance", "Total expenditures", "", "usd"),
    "oepp": ("finance", "Operating expenditure per pupil", "", "usd"),
    "iepp": ("finance", "Instructional expenditure per pupil", "", "usd"),
    "eav": ("finance", "Equalized assessed valuation per pupil", "", "usd"),
    "tax": ("finance", "Total tax rate (per $100 of EAV)", "", "num"),
    "revProp": ("finance", "Revenue share: local property taxes", "%", "pct"),
    "revOL": ("finance", "Revenue share: other local funding", "%", "pct"),
    "revGSA": ("finance", "Revenue share: general state aid / evidence-based funding", "%", "pct"),
    "revOS": ("finance", "Revenue share: other state funding", "%", "pct"),
    "revFed": ("finance", "Revenue share: federal funding", "%", "pct"),
    "fInst": ("finance", "Expenditure by function: instruction", "%", "pct"),
    "fAdm": ("finance", "Expenditure by function: general administration", "%", "pct"),
    "fSup": ("finance", "Expenditure by function: supporting services", "%", "pct"),
    "fOth": ("finance", "Expenditure by function: other", "%", "pct"),
    "fEd": ("finance", "Expenditure by fund: education", "%", "pct"),
    "fOBM": ("finance", "Expenditure by fund: operations and maintenance", "%", "pct"),
    "fTr": ("finance", "Expenditure by fund: transportation", "%", "pct"),
    "fDebt": ("finance", "Expenditure by fund: debt service", "%", "pct"),
    "fTort": ("finance", "Expenditure by fund: tort", "%", "pct"),
    "fIMRF": ("finance", "Expenditure by fund: municipal retirement and Social Security", "%", "pct"),
    "fFire": ("finance", "Expenditure by fund: fire prevention and safety", "%", "pct"),
    "fCap": ("finance", "Expenditure by fund: capital projects", "%", "pct"),
    "coll16": ("outcomes", "Graduates enrolled in college within 16 months", "%", "pct"),
    "remed": ("outcomes", "Graduates needing remedial courses at community college", "%", "pct"),
    "satR": ("outcomes", "SAT average score: reading and writing", "", "num"),
    "satM": ("outcomes", "SAT average score: math", "", "num"),
    "act11E": ("outcomes", "ACT average score, grade 11: English language arts", "", "num"),
    "act11M": ("outcomes", "ACT average score, grade 11: math", "", "num"),
    "act11S": ("outcomes", "ACT average score, grade 11: science", "", "num"),
    "pe": ("classes", "Days of physical education per week", "", "num"),
    "totPP": ("finance", "Total per-pupil expenditure (federal, state and local)", "", "usd"),
    "ebf": ("finance", "Evidence-based funding: percent of adequacy", "%", "pct"),
    "pension": ("finance", "Pension obligation per pupil", "", "usd"),
    "kids3": ("kinder", "Kindergartners ready in all three areas", "%", "pct"),
    "kidsSE": ("kinder", "Kindergartners ready: social and emotional", "%", "pct"),
    "kidsLL": ("kinder", "Kindergartners ready: language and literacy", "%", "pct"),
    "kidsM": ("kinder", "Kindergartners ready: math", "%", "pct"),
    "oss": ("discipline", "Students with out-of-school suspensions", "%", "pct"),
    "iss": ("discipline", "Students with in-school suspensions", "%", "pct"),
    "expelP": ("discipline", "Students expelled", "%", "pct"),
    "ap": ("discipline", "Students in Advanced Placement courses", "%", "pct"),
    "notProm": ("outcomes", "Students not promoted to the next grade (K-8)", "%", "pct"),
    "collegePrep": ("outcomes", "High school graduates in a college preparatory program", "%", "pct"),
    "generalEd": ("outcomes", "High school graduates in a general education program", "%", "pct"),
    "vocEd": ("outcomes", "High school graduates in a vocational education program", "%", "pct"),
    "actPctClass": ("outcomes", "Graduating class that took the ACT", "%", "pct"),
    "tuition": ("finance", "Per capita tuition charge", "", "usd"),
}


def num(s):
    s = s.strip().replace("$", "").replace(",", "")
    if not s:
        return None
    try:
        return float(s)
    except ValueError:
        return None


def load_txt(path, measures):
    lines = [l for l in open(path).read().split("\n") if l.strip()]
    keys = lines[0].split(" ", 1)[1].split(",")
    for l in lines[1:]:
        tag, body = l.split(" ", 1)
        yr = int(tag[1:])
        for k, f in zip(keys, body.split("~")):
            d, s, fy, flag = (f.split("^") + ["", "", "", "0"])[:4]
            m = measures.setdefault(k, {"d": [], "s": [], "stateUnit": False})
            dv, sv = num(d), num(s)
            if dv is not None:
                m["d"].append([yr, dv, fy])
            if sv is not None:
                m["s"].append([yr, sv, fy])
            if flag == "1" and sv is not None:
                m["stateUnit"] = True

IGAP_SUB = {"R": "reading", "M": "math", "W": "writing (6 to 32 scale)", "L": "language arts", "S": "science", "SS": "social science"}


def load_news(path, raw, extra):
    for l in open(path).read().split("\n"):
        if not l.strip() or l.startswith("#"):
            continue
        parts = l.split("|")
        if len(parts) < 4:
            continue
        yr, keytxt, d, s = int(parts[0]), parts[1], parts[2], parts[3]
        key = keytxt.split(" ")[0].split("(")[0]
        if " me" in keytxt or key in ("truantN",) and False:
            continue
        key = {"notPromoted": "notProm"}.get(key, key)
        fy = ""
        mfy = re.search(r"FY (\d{4}-\d{2})", keytxt)
        if mfy:
            fy = mfy.group(1)
        m = raw.setdefault(key, {"d": [], "s": [], "stateUnit": False})
        dv, sv = num(d), num(s)
        if dv is not None and not any(p[0] == yr for p in m["d"]):
            m["d"].append([yr, dv, fy])
        if sv is not None and not any(p[0] == yr for p in m["s"]):
            m["s"].append([yr, sv, fy])
        m["np"] = True
        mi = re.match(r"igap(SS|R|M|W|L|S)(\d+)$", key)
        if mi and key not in extra:
            extra[key] = ("igap", f"IGAP average score: {IGAP_SUB[mi.group(1)]}, grade {mi.group(2)}", "", "num")


def main():
    raw = {}
    load_txt(os.path.join(HERE, "rc_2002_2017.txt"), raw)
    for extra in sorted(f for f in os.listdir(HERE) if re.match(r"rc_\d{4}_\d{4}\.txt$", f) and f != "rc_2002_2017.txt"):
        load_txt(os.path.join(HERE, extra), raw)
    extra = {}
    load_news(os.path.join(HERE, "newspaper_rc.txt"), raw, extra)
    order = {"R": 0, "L": 1, "W": 2, "M": 3, "S": 4, "SS": 5}
    for k in sorted(extra, key=lambda k: (int(re.search(r"\d+", k).group()), order[re.match(r"igap(SS|R|M|W|L|S)", k).group(1)])):
        M[k] = extra[k]
    out = []
    for k, (sec, title, unit, kind) in M.items():
        r = raw.get(k)
        if not r or not r["d"]:
            continue
        r["d"].sort(key=lambda p: p[0]); r["s"].sort(key=lambda p: p[0])
        o = {"id": k, "section": sec, "title": title, "unit": unit, "kind": kind,
             "stateUnit": r["stateUnit"], "d": r["d"], "s": r["s"]}
        if r.get("np"):
            o["np"] = True
        out.append(o)
    ach = json.load(open(os.path.join(HERE, "achievement.json")))
    out = [{"id": a["id"], "section": "achievement", "title": a["title"], "unit": "%", "kind": "pct", "stateUnit": False,
            "d": [[y, v, ""] for y, v in a["d"]], "s": [[y, v, ""] for y, v in a["s"]], "breaks": a["breaks"], "test": True} for a in ach] + out
    rk = json.load(open(os.path.join(HERE, "ranking.json")))
    out.insert(next(i for i, x in enumerate(out) if x["id"] == "elaAll"), rk)
    years = sorted({p[0] for m in out for p in m["d"]})
    data = {
        "district": "Decatur SD 61",
        "rcdts": "39-055-0610-25",
        "years": [years[0], years[-1]],
        "sections": [{"id": a, "title": b} for a, b in SECTIONS],
        "measures": out,
    }
    json.dump(data, open(os.path.join(HERE, "data.json"), "w"), separators=(",", ":"))
    tpl = open(os.path.join(HERE, "template.html")).read()
    page = tpl.replace("/*DATA*/", json.dumps(data, separators=(",", ":")))
    open(os.path.join(HERE, "index.html"), "w").write(page)
    print(len(out), "measures", years[0], "-", years[-1])


if __name__ == "__main__":
    main()
