# The House of the Dead 2 (NAOMI arcade) reverse-engineering names

Function names for the arcade version of **The House of the Dead 2** (Sega NAOMI, SH-4). The program ROM is imported into Ghidra, and every function has a name (0 `FUN_` left). The names are provisional. They come from referenced strings or from size/shape rules, not from verified behaviour.

| Program | Processor | Base | Functions | Notes |
|---|---|---|---|---|
| `epr-21585.ic22` (program EPROM) | SuperH4:LE:32 | 0x0C020000 | 1883 | 47 string names (`s_*`), rest structural `func_<role>_<addr>` |

- The base was checked with a prologue scan (`tools/basechk4.py`): 3401 hits at 0x0C020000, against 1210 for the next candidate.
- ic22 has no NAOMI header. Code fills only the first 1 MB; the rest is data.
- `mpr-21393.ic8` starts with the same 96 bytes and holds about 1 MB of code too. It looks like an older build of the program that the EPROM replaces. It was not imported.
- The other mask ROMs showed no SH-4 code in the prologue scan.

The Windows PC version already has a public reverse-engineering project, `GitFist/hotd2-re`, so it is not covered here.

Files: `ghidra/names_*.txt` holds hand-format lines (address, name, comment). `ghidra/funcinfo_*.tsv` is the function list with callees and strings. `ghidra/scripts/` holds the Ghidra scripts. `tools/` holds the import, base-check and naming helpers. Run order: `gimport.py hotd2a.bin@0x0C020000`, `xname.py`, `feat.py`, `autoname.py`, `gapply.py`. No game data is included.
