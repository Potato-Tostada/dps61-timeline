# Report card dashboard progress

Status: FINISHED (2026-12-17)

- 2002-2017: rc_2002_2017.txt, from ISBE report card data files (rcYY.zip + layout), Decatur rows 390550610*.
- 2018-2026: rc_2018_2026.txt, from ISBE Report Card public data sets (xlsx), district row 39-055-0610-25 and the Statewide row.
  Read in Chrome on www.isbe.net with SheetJS. Replaces the earlier partial 2018-2020 PDF values.
- build_data.py builds data.json and index.html from template.html (123 measures, 8 sections). Run: python3 build_data.py
- Known gaps: 2013 file has no teacher fields; 2020 file's Hispanic-teacher value duplicated the Black-teacher value and was dropped;
  finance state values for EAV and tax rate are the unit-district average (2002-2017) and absent after 2017.
