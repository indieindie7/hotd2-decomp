"""gapply.py <prog in project>=<names file> ... : ApplyNames.java on each prog, then re-export funcinfo + decomp dump (project HOTD)."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
sys.argv, args = [sys.argv[0]], sys.argv[1:]
import gimport as gi  # argv emptied: its import loop runs on nothing
for a in args:
    f, _, names = a.partition("=")
    n = os.path.splitext(f)[0]
    rc0 = gi.run(["-process", f, "-noanalysis", "-postScript", "ApplyNames.java", os.path.abspath(names)], "apply_%s.log" % n)
    rc1 = gi.run(["-process", f, "-noanalysis", "-readOnly", "-postScript", "ExportFuncInfo.java", os.path.join(gi.G, "funcinfo_%s.tsv" % n)], "export_%s.log" % n)
    rc2 = gi.run(["-process", f, "-noanalysis", "-readOnly", "-postScript", "CsDumpAll.java", os.path.join(gi.G, "decomp_%s.c" % n)], "dump_%s.log" % n)
    tsv = os.path.join(gi.G, "funcinfo_%s.tsv" % n)
    left = sum(1 for l in open(tsv, encoding="utf-8", errors="replace") if l.startswith("F ") and " FUN_" in l)
    print(f, "rc", rc0, rc1, rc2, "FUN_ left", left, flush=True)
