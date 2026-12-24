import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from iplab.core import *
from iplab import fixtures as f

def show(label, auth, terms, infr, code):
    a, o, i, l = authorship_assessment(auth), ownership_check(terms), infringement_flags(infr), licence_check(code)
    g = ip_gate(a, o, i, l)
    print(f"{label}: gate={g['verdict']} authorship={a['verdict']} ownership={o['verdict']} "
          f"infringement={i['risk']} licences={l['verdict']}")
    for r in g["reasons"]: print(f"  - {r}")
    for w in a["warnings"]: print(f"  ! {w}")
    return g

def main():
    print("AI launch IP and ownership lab (fictional, offline; not legal advice)")
    show("Documented guide, clear terms, permissive code", f.STRONG_AUTHORSHIP, f.CLEAR_TERMS, f.CLEAN_OUTPUT, f.PERMISSIVE_CODE)
    show("Prompt-only output, silent terms", f.PROMPTS_ONLY, f.SILENT_TERMS, f.CLEAN_OUTPUT, f.PERMISSIVE_CODE)
    show("Vendor claims outputs", f.STRONG_AUTHORSHIP, f.VENDOR_CLAIMS, f.CLEAN_OUTPUT, f.PERMISSIVE_CODE)
    show("Verbatim-looking output", f.STRONG_AUTHORSHIP, f.CLEAR_TERMS, f.RISKY_OUTPUT, f.PERMISSIVE_CODE)
    show("Copyleft engine in proprietary product", f.STRONG_AUTHORSHIP, f.CLEAR_TERMS, f.CLEAN_OUTPUT, f.COPYLEFT_CODE)
    return 0
if __name__ == "__main__":
    raise SystemExit(main())
