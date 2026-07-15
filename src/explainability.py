"""
Explainability Module
---------------------
This module generates business-friendly reasons
for why a transaction may be fraudulent.
"""

def get_reasons(data):
    """
    Generate fraud reasons based on transaction details.

    Parameters
    ----------
    data : dict
        Dictionary containing transaction information.

    Returns
    -------
    list
        List of fraud reasons.
    """

    reasons = []

    # Large Amount
    if data["Amount"] > 30000:
        reasons.append("Large Amount")

    # International Transaction
    if data["International"] == 1:
        reasons.append("International Transaction")

    # Night Transaction
    if data["Hour"] < 5:
        reasons.append("Night Transaction")

    # Previous Fraud History
    if data["Previous_Fraud"] == 1:
        reasons.append("Previous Fraud History")

    # Weekend Transaction
    if data.get("Weekend", 0) == 1:
        reasons.append("Weekend Transaction")

    # No suspicious behaviour
    if len(reasons) == 0:
        reasons.append("Normal Behaviour")

    return reasons


# ==========================
# Testing
# ==========================
if __name__ == "__main__":

    sample = {
        "Amount": 45000,
        "Hour": 2,
        "International": 1,
        "Weekend": 1,
        "Previous_Fraud": 1
    }

    print("Transaction Details:")
    print(sample)

    print("\nFraud Reasons:")

    for reason in get_reasons(sample):
        print("✓", reason)