# app/workflow/state.py

from typing import TypedDict, Optional


class LoanUnderwritingState(TypedDict):

    # ====================================
    # INPUT FILES
    # ====================================

    aadhaar_path: str

    salary_slip_path: str

    bank_statement_path: str


    # ====================================
    # OCR OUTPUTS
    # ====================================

    aadhaar_raw_text: Optional[str]

    salary_raw_text: Optional[str]

    bank_raw_text: Optional[str]


    # ====================================
    # STRUCTURED DATA
    # ====================================

    extracted_data: Optional[dict]


    # ====================================
    # VALIDATION
    # ====================================

    validation_status: Optional[str]

    validation_errors: Optional[list]


    # ====================================
    # UNDERWRITING
    # ====================================

    risk_score: Optional[int]

    underwriting_decision: Optional[str]

    underwriting_reason: Optional[str]


    # ====================================
    # DATABASE
    # ====================================

    application_id: Optional[str]

    persistence_status: Optional[str]


    # ====================================
    # HUMAN REVIEW
    # ====================================

    requires_human_review: Optional[bool]