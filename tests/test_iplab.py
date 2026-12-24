import pytest
from iplab.core import *
from iplab import fixtures as f

def test_prompts_alone_weak_and_warned():
    r = authorship_assessment(f.PROMPTS_ONLY)
    assert r["verdict"] == "WEAK" and any("PROMPTS_ALONE_WARNING" in w for w in r["warnings"])
def test_prompts_plus_human_work_not_weak():
    ev = AuthorshipEvidence(prompts_only=True, human_original_material=True, human_revisions=3, documented=True, contributors_named=True)
    assert authorship_assessment(ev)["verdict"] in {"MODERATE", "STRONG"}
def test_strong_authorship(): assert authorship_assessment(f.STRONG_AUTHORSHIP)["verdict"] == "STRONG"
def test_no_evidence_is_weak(): assert authorship_assessment(AuthorshipEvidence())["verdict"] == "WEAK"
def test_undocumented_warns():
    r = authorship_assessment(AuthorshipEvidence(human_original_material=True))
    assert any("not documented" in w for w in r["warnings"])
def test_clear_terms(): assert ownership_check(f.CLEAR_TERMS) == {"verdict": "CLEAR", "issues": []}
def test_silent_terms_gap_mentions_writing():
    r = ownership_check(f.SILENT_TERMS)
    assert r["verdict"] == "GAP" and any("not in writing" in i for i in r["issues"])
def test_vendor_claim_conflict(): assert ownership_check(f.VENDOR_CLAIMS)["verdict"] == "CONFLICT"
def test_vendor_training_flagged():
    r = ownership_check(OwnershipTerms(in_writing=True, covers_outputs=True, covers_inputs=True, vendor_may_train_on_inputs=True, indemnity_addressed=True))
    assert any("train on your inputs" in i for i in r["issues"])
def test_clean_output_low_risk(): assert infringement_flags(f.CLEAN_OUTPUT)["risk"] == "LOW"
def test_verbatim_high_risk(): assert infringement_flags(f.RISKY_OUTPUT)["risk"] == "HIGH"
def test_licensed_verbatim_not_high():
    r = infringement_flags(InfringementCheck(long_verbatim_excerpt=True, source_licensed=True, similarity_review_done=True))
    assert r["risk"] == "MEDIUM"
def test_trademark_flagged():
    r = infringement_flags(InfringementCheck(trademark_or_logo_present=True, source_licensed=True, similarity_review_done=True))
    assert any("trademark" in x for x in r["flags"])
def test_licence_classes():
    assert licence_class("MIT") == "permissive"
    assert licence_class("Apache-2.0") == "permissive"
    assert licence_class("GPL-3.0") == "strong-copyleft"
    assert licence_class("LGPL-3.0") == "weak-copyleft"
    assert licence_class("SomeCustomTerms") == "unknown"
def test_permissive_code_clear(): assert licence_check(f.PERMISSIVE_CODE)["verdict"] == "CLEAR"
def test_copyleft_proprietary_issue(): assert licence_check(f.COPYLEFT_CODE, "proprietary")["verdict"] == "ISSUES"
def test_copyleft_internal_only_no_distribution_issue():
    code = [CodeComponent("fictional-engine", "GPL-3.0", distributed=False)]
    assert licence_check(code, "internal-only")["verdict"] == "CLEAR"
def test_copyleft_with_source_offer_clear():
    code = [CodeComponent("fictional-engine", "GPL-3.0", source_offer_made=True)]
    assert licence_check(code, "proprietary")["verdict"] == "CLEAR"
def test_notice_not_preserved_flagged():
    code = [CodeComponent("fictional-parser", "MIT", notice_preserved=False)]
    assert any("notice" in i for i in licence_check(code)["issues"])
def test_unknown_licence_flagged():
    code = [CodeComponent("mystery", "???")]
    assert any("unknown licence" in i for i in licence_check(code)["issues"])
def test_bad_distribution_raises():
    with pytest.raises(ValueError): licence_check([], "everywhere")
def test_gate_ready_review_pause():
    ready = ip_gate(authorship_assessment(f.STRONG_AUTHORSHIP), ownership_check(f.CLEAR_TERMS), infringement_flags(f.CLEAN_OUTPUT), licence_check(f.PERMISSIVE_CODE))
    review = ip_gate(authorship_assessment(f.PROMPTS_ONLY), ownership_check(f.SILENT_TERMS), infringement_flags(f.CLEAN_OUTPUT), licence_check(f.PERMISSIVE_CODE))
    pause = ip_gate(authorship_assessment(f.STRONG_AUTHORSHIP), ownership_check(f.CLEAR_TERMS), infringement_flags(f.RISKY_OUTPUT), licence_check(f.PERMISSIVE_CODE))
    assert (ready["verdict"], review["verdict"], pause["verdict"]) == ("READY", "REVIEW", "PAUSE")
