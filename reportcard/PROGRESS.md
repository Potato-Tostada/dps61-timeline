# Report card dashboard progress

Status: FINISHED (2026-12-17)

- 2002-2017: rc_2002_2017.txt, from ISBE report card data files (rcYY.zip + layout), Decatur rows 390550610*.
- 2018-2026: rc_2018_2026.txt, from ISBE Report Card public data sets (xlsx), district row 39-055-0610-25 and the Statewide row.
  Read in Chrome on www.isbe.net with SheetJS. Replaces the earlier partial 2018-2020 PDF values.
- build_data.py builds data.json and index.html from template.html (123 measures, 8 sections). Run: python3 build_data.py
- Known gaps: 2013 file has no teacher fields; 2020 file's Hispanic-teacher value duplicated the Black-teacher value and was dropped;
  finance state values for EAV and tax rate are the unit-district average (2002-2017) and absent after 2017.

## 1988-1994 newspaper data (added 2026-12-18)
- newspaper_rc.txt: District/State figures transcribed from Herald & Review report card inserts and stories
  (1989-10-25 A1, 1990-10-28 insert, 1991-10-27 insert, 1992-11-08 insert, 1993-10-27 A1, 1994-10-30 insert), read from Newspapers.com scans.
- Not found or not in archive: 1986-1988 inserts, 1993 insert (Oct 31), 1995-2001 inserts. 1998 A1 story has relative statements only.
