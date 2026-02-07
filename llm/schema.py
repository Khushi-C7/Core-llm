from pydantic import BaseModel
from typing import Optional


class CorepSchema(BaseModel):
    """
    Expected structured output from the LLM.

    This schema ensures:
    - consistent field names
    - structured validation
    - safe parsing of LLM output
    """

    CET1_Capital: Optional[float] = None
    AT1_Capital: Optional[float] = None
    Tier2_Capital: Optional[float] = None
    Total_Own_Funds: Optional[float] = None
    rule_reference: Optional[str] = None