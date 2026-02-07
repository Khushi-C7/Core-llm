import pandas as pd


def render_corep_table(corep_data):
    """
    Converts COREP structured data into a table format
    suitable for Streamlit display.

    Input:
        corep_data (dict or CorepSchema)

    Output:
        pandas DataFrame
    """

    # Support both dict and Pydantic object
    if hasattr(corep_data, "dict"):
        corep_data = corep_data.dict()

    table = {
        "Field": [
            "CET1 Capital",
            "AT1 Capital",
            "Tier2 Capital",
            "Total Own Funds"
        ],
        "Value": [
            corep_data.get("CET1_Capital"),
            corep_data.get("AT1_Capital"),
            corep_data.get("Tier2_Capital"),
            corep_data.get("Total_Own_Funds")
        ]
    }

    df = pd.DataFrame(table)
    return df