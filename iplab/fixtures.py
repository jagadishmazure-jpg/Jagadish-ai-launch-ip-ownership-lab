"""Fictional scenarios. No real works, people, or companies."""
from .core import AuthorshipEvidence, OwnershipTerms, InfringementCheck, CodeComponent

STRONG_AUTHORSHIP = AuthorshipEvidence(human_original_material=True, human_selection_arrangement=True,
    human_revisions=4, documented=True, contributors_named=True)
PROMPTS_ONLY = AuthorshipEvidence(prompts_only=True, documented=True)
CLEAR_TERMS = OwnershipTerms(in_writing=True, covers_outputs=True, covers_inputs=True, indemnity_addressed=True)
SILENT_TERMS = OwnershipTerms()
VENDOR_CLAIMS = OwnershipTerms(in_writing=True, covers_outputs=True, covers_inputs=True,
    vendor_claims_outputs=True, indemnity_addressed=True)
CLEAN_OUTPUT = InfringementCheck(similarity_review_done=True)
RISKY_OUTPUT = InfringementCheck(resembles_known_work=True, long_verbatim_excerpt=True)
PERMISSIVE_CODE = [CodeComponent("fictional-parser", "MIT"), CodeComponent("fictional-http", "Apache-2.0")]
COPYLEFT_CODE = [CodeComponent("fictional-engine", "GPL-3.0")]
