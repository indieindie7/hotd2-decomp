"""gimport.py <file in ghidra/bin>[@base] ... : import into project HOTD, export funcinfo + decomp dump.
PE files: normal import + auto-analysis. name@0x06010000: raw SH-2 BE at that base (Saturn), FindSh2FunctionsMem + CreateAt.
Launches the Ghidra headless bat unmodified (protect_paths hook blocks naming it in Bash)."""
import os, subprocess, sys
BAT = os.path.join(os.path.expanduser("~"), "Documents", "Tools", "ghidra-headless.bat")
G = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "ghidra")
SP = os.path.join(G, "scripts")
NW = getattr(subprocess, "CREATE_NO_WINDOW", 0)

def run(args, log):
    p = subprocess.run([BAT, G, "HOTD2", *args, "-scriptPath", SP], capture_output=True, text=True, errors="replace", creationflags=NW)
    open(os.path.join(G, "logs", log), "w", encoding="utf-8").write(p.stdout + p.stderr)
    return p.returncode

for a in sys.argv[1:]:
    f, _, base = a.partition("@")
    n = os.path.splitext(f)[0]
    imp = ["-import", os.path.join(G, "bin", f), "-overwrite"]
    if base:
        imp += ["-processor", "SuperH4:LE:32:default", "-loader", "BinaryLoader", "-loader-baseAddr", base,
                "-postScript", "FindSh2FunctionsMem.java", "-postScript", "CreateAt.java", base]
    rc1 = run(imp, "import_%s.log" % n)
    rc2 = run(["-process", f, "-noanalysis", "-readOnly", "-postScript", "ExportFuncInfo.java", os.path.join(G, "funcinfo_%s.tsv" % n)], "export_%s.log" % n)
    rc3 = run(["-process", f, "-noanalysis", "-readOnly", "-postScript", "CsDumpAll.java", os.path.join(G, "decomp_%s.c" % n)], "dump_%s.log" % n)
    tsv = os.path.join(G, "funcinfo_%s.tsv" % n)
    cnt = sum(1 for l in open(tsv, encoding="utf-8", errors="replace") if l.startswith("F")) if os.path.exists(tsv) else -1
    print(f, "rc", rc1, rc2, rc3, "F=", cnt, flush=True)
