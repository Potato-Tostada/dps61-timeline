# Report card dashboard progress

Status: IN PROGRESS

Done
- 2002-2017: extracted from ISBE report card data files (rcYY.zip + layout) into rc_2002_2017.txt.
  Format: one line per year, fields in KEYS order, each "district^state^fiscalYear^stateIsUnitDistrictAvg".
  Method: in Chrome on www.isbe.net, JSZip + SheetJS, Decatur rows start with 390550610, district/state fields matched by layout label.

Left
- 2018-2026: Public Data Set xlsx files (isbe.net Report Card Data Library). Pull the same measures for Decatur SD 61 (39055061025) and the state.
- Build reportcard/index.html (line charts, district blue vs state orange, measure picker by section, no commentary, sources per chart).
- Merge to main at reportcard/index.html, mark this file FINISHED.
