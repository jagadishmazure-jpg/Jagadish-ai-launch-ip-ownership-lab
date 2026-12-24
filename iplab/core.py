"""IP / ownership checks. Screening heuristics only -- not legal advice.

Core ideas:
- A prompt alone is weak authorship evidence; documented human creative
  contribution (selection, arrangement, revision, original material) is stronger.
- Output ownership should be in writing; silence is a gap, a vendor claim
  on outputs is a conflict to resolve before launch.
- Infringement flags are prompts to review, not findings of infringement.
- Code licences: permissive vs copyleft duties differ, especially when
  distributing a proprietary product.
"""
from dataclasses import dataclass, field

PERMISSIVE = {"mit", "apache-2.0", "bsd-2-clause", "bsd-3-clause", "isc", "unlicense"}
STRONG_COPYLEFT = {"gpl-2.0", "gpl-3.0", "agpl-3.0"}
WEAK_COPYLEFT = {"lgpl-2.1", "lgpl-3.0", "mpl-2.0", "epl-2.0"}

@dataclass(frozen=True)
class AuthorshipEvidence:
    prompts_only: bool = False
    human_original_material: bool = False
    human_selection_arrangement: bool = False
    human_revisions: int = 0
    documented: bool = False
    contributors_named: bool = False

@dataclass(frozen=True)
class OwnershipTerms:
    in_writing: bool = False
    covers_outputs: bool = False
    covers_inputs: bool = False
    vendor_claims_outputs: bool = False
    vendor_may_train_on_inputs: bool = False
    indemnity_addressed: bool = False

@dataclass(frozen=True)
class InfringementCheck:
    resembles_known_work: bool = False
    long_verbatim_excerpt: bool = False
    trademark_or_logo_present: bool = False
    real_person_likeness: bool = False
    source_licensed: bool = False
    similarity_review_done: bool = False

@dataclass(frozen=True)
class CodeComponent:
    name: str
    licence: str
    modified: bool = False
    distributed: bool = True
    notice_preserved: bool = True
    source_offer_made: bool = False

def authorship_assessment(ev: AuthorshipEvidence) -> dict:
    warnings = []
    score = 0
    if ev.human_original_material: score += 3
    if ev.human_selection_arrangement: score += 2
    if ev.human_revisions >= 3: score += 2
    elif ev.human_revisions >= 1: score += 1
    if ev.documented: score += 1
    if ev.contributors_named: score += 1
    if ev.prompts_only:
        warnings.append("PROMPTS_ALONE_WARNING: a prompt by itself is weak evidence of human authorship; document human creative contribution")
        # Prompts alone cannot be upgraded by paperwork alone.
        if not (ev.human_original_material or ev.human_selection_arrangement or ev.human_revisions):
            return {"verdict": "WEAK", "score": score, "warnings": warnings}
    if not ev.documented:
        warnings.append("authorship contribution is not documented")
    verdict = "STRONG" if score >= 6 else "MODERATE" if score >= 3 else "WEAK"
    return {"verdict": verdict, "score": score, "warnings": warnings}

def ownership_check(terms: OwnershipTerms) -> dict:
    issues = []
    if not terms.in_writing:
        issues.append("output ownership is not in writing")
    if terms.in_writing and not terms.covers_outputs:
        issues.append("written terms do not cover outputs")
    if not terms.covers_inputs:
        issues.append("written terms do not cover inputs you supply")
    if terms.vendor_claims_outputs:
        issues.append("vendor claims rights in outputs")
    if terms.vendor_may_train_on_inputs:
        issues.append("vendor may train on your inputs")
    if not terms.indemnity_addressed:
        issues.append("indemnity for third-party claims is not addressed")
    if terms.vendor_claims_outputs:
        verdict = "CONFLICT"
    elif issues:
        verdict = "GAP"
    else:
        verdict = "CLEAR"
    return {"verdict": verdict, "issues": issues}

def infringement_flags(check: InfringementCheck) -> dict:
    flags = []
    if check.long_verbatim_excerpt: flags.append("long verbatim excerpt present")
    if check.resembles_known_work: flags.append("output resembles a known work")
    if check.trademark_or_logo_present: flags.append("trademark or logo present")
    if check.real_person_likeness: flags.append("real person likeness present")
    if flags and not check.source_licensed:
        flags.append("no licence recorded for the flagged source material")
    if flags and not check.similarity_review_done:
        flags.append("similarity review not done")
    serious = check.long_verbatim_excerpt or check.real_person_likeness
    if serious and not check.source_licensed:
        risk = "HIGH"
    elif flags:
        risk = "MEDIUM"
    else:
        risk = "LOW"
    return {"risk": risk, "flags": flags}

def licence_class(licence: str) -> str:
    key = licence.strip().lower()
    if key in PERMISSIVE: return "permissive"
    if key in STRONG_COPYLEFT: return "strong-copyleft"
    if key in WEAK_COPYLEFT: return "weak-copyleft"
    return "unknown"

def licence_check(components, distribution: str = "proprietary") -> dict:
    """distribution: 'proprietary', 'open-source', or 'internal-only'."""
    if distribution not in {"proprietary", "open-source", "internal-only"}:
        raise ValueError(f"unknown distribution model: {distribution!r}")
    issues = []
    for c in components:
        cls = licence_class(c.licence)
        if cls == "unknown":
            issues.append(f"{c.name}: unknown licence {c.licence!r} -- identify it before use")
        if not c.notice_preserved:
            issues.append(f"{c.name}: licence/copyright notice not preserved")
        if cls == "strong-copyleft" and c.distributed and distribution == "proprietary" and not c.source_offer_made:
            issues.append(f"{c.name}: strong-copyleft component in a distributed proprietary product without a source offer")
        if cls == "weak-copyleft" and c.modified and c.distributed and not c.source_offer_made:
            issues.append(f"{c.name}: modified weak-copyleft component distributed without source for that component")
    return {"verdict": "ISSUES" if issues else "CLEAR", "issues": issues,
            "classes": {c.name: licence_class(c.licence) for c in components}}

def ip_gate(authorship, ownership, infringement, licences) -> dict:
    """Combine the four checks into READY / REVIEW / PAUSE."""
    reasons = []
    pause = False
    if ownership["verdict"] == "CONFLICT":
        pause = True; reasons.append("ownership conflict with vendor")
    if infringement["risk"] == "HIGH":
        pause = True; reasons.append("high infringement flags unresolved")
    if any("strong-copyleft" in i for i in licences["issues"]):
        pause = True; reasons.append("strong-copyleft conflict in proprietary distribution")
    if authorship["verdict"] == "WEAK":
        reasons.append("weak human-authorship evidence")
    if ownership["verdict"] == "GAP":
        reasons.append("ownership terms have gaps")
    if infringement["risk"] == "MEDIUM":
        reasons.append("infringement flags need review")
    if licences["verdict"] == "ISSUES" and not pause:
        reasons.append("code licence issues need fixing")
    verdict = "PAUSE" if pause else "REVIEW" if reasons else "READY"
    return {"verdict": verdict, "reasons": reasons}
