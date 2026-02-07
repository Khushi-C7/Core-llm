from typing import List
from llm.schema import CorepSchema


def validate_corep(data: CorepSchema) -> List[str]:
    """
    Perform basic validation checks on COREP Own Funds data.

    Returns a list of validation warnings.
    """

    warnings = []

    # Extract values safely
    cet1 = data.CET1_Capital
    at1 = data.AT1_Capital
    tier2 = data.Tier2_Capital
    total = data.Total_Own_Funds

    # Rule 1: Total Own Funds consistency
    if None not in (cet1, at1, tier2, total):
        expected_total = cet1 + at1 + tier2
        if total != expected_total:
            warnings.append(
                "Total Own Funds does not equal CET1 + AT1 + Tier 2."
            )

    # Rule 2: Negative values check
    for field_name, value in {
        "CET1 Capital": cet1,
        "AT1 Capital": at1,
        "Tier 2 Capital": tier2,
        "Total Own Funds": total
    }.items():
        if value is not None and value < 0:
            warnings.append(f"{field_name} cannot be negative.")

    # Rule 3: Missing mandatory fields
    mandatory_fields = {
        "CET1 Capital": cet1,
        "Total Own Funds": total
    }

    for field_name, value in mandatory_fields.items():
        if value is None:
            warnings.append(f"{field_name} is missing.")

    return warnings