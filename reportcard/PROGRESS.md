# Report card dashboard progress

Status: IN PROGRESS (page live with 2002-2017; 2018-2026 still to add)

Done
- 2002-2017: extracted from ISBE report card data files (rcYY.zip + layout) into rc_2002_2017.txt.
  Format: one line per year, fields in KEYS order, each "district^state^fiscalYear^stateIsUnitDistrictAvg".
  Method: in Chrome on www.isbe.net, JSZip + SheetJS, Decatur rows start with 390550610, district/state fields matched by layout label.
- build_data.py: reads rc_2002_2017.txt plus any other rc_YYYY_YYYY.txt in this folder (same format, same KEYS line),
  writes data.json (101 measures, 6 sections) and builds index.html from template.html. Run: python3 build_data.py
- index.html built (line charts, District 61 blue vs Illinois orange, section picker + measure jump, sources under each chart),
  checked in headless Chromium (101 charts drawn, no script errors), merged to main: /reportcard/.

Left
- 2018-2026: Public Data Set xlsx files (isbe.net Report Card Data Library). Pull the same measures for Decatur SD 61 (39055061025)
  and the state, save as rc_2018_2026.txt in the same format (KEYS line + Y2018..Y2026 lines), rerun build_data.py, commit, merge to main.
  Note (2026-12-18 run): the cloud run could not reach isbe.net, illinoisreportcard.com or apps.isbe.net (shell blocked by network
  allowlist; web fetch needed a permission approval nobody was present to give). This step needs a run with browser access
  (Claude in Chrome / "Require this computer") or the xlsx files uploaded to the repo.
- New measures that only exist from 2018 on (e.g. chronic absenteeism, teacher attendance, 9th grade on track, early childhood,
  per-pupil spending under ESSA) should be added to M in build_data.py with a section when that data is gathered.
- When 2018-2026 is in, mark this file FINISHED.
