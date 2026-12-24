import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from iplab.core import *
from iplab import fixtures as f

checks = []
def check(name, ok, detail=""):
    checks.append(ok); print(f"{'PASS' if ok else 'FAIL'}  {name}: {detail}")

a = authorship_assessment(f.PROMPTS_ONLY)
check("prompts-alone-is-weak-with-warning", a["verdict"] == "WEAK" and any("PROMPTS_ALONE" in w for w in a["warnings"]), a["verdict"])
check("documented-human-work-is-strong", authorship_assessment(f.STRONG_AUTHORSHIP)["verdict"] == "STRONG")
check("silent-terms-are-a-gap", ownership_check(f.SILENT_TERMS)["verdict"] == "GAP")
check("vendor-claim-is-conflict-and-pauses", ip_gate(authorship_assessment(f.STRONG_AUTHORSHIP), ownership_check(f.VENDOR_CLAIMS), infringement_flags(f.CLEAN_OUTPUT), licence_check(f.PERMISSIVE_CODE))["verdict"] == "PAUSE")
check("verbatim-unlicensed-is-high-risk", infringement_flags(f.RISKY_OUTPUT)["risk"] == "HIGH")
check("mit-is-permissive-gpl-is-strong-copyleft", licence_class("MIT") == "permissive" and licence_class("GPL-3.0") == "strong-copyleft")
check("copyleft-in-proprietary-pauses", licence_check(f.COPYLEFT_CODE)["verdict"] == "ISSUES")
check("clean-scenario-is-ready", ip_gate(authorship_assessment(f.STRONG_AUTHORSHIP), ownership_check(f.CLEAR_TERMS), infringement_flags(f.CLEAN_OUTPUT), licence_check(f.PERMISSIVE_CODE))["verdict"] == "READY")
print(f"evaluation gate: {'PASSED' if all(checks) else 'FAILED'} ({sum(checks)}/{len(checks)} checks)")
raise SystemExit(0 if all(checks) else 1)
