def get_fraud_reasons(data):

    reasons = []


    if data["Amount"] > 30000:
        reasons.append(
            "Large Transaction Amount"
        )


    if data["International"] == 1:
        reasons.append(
            "International Transaction"
        )


    if data["Hour"] < 5 or data["Hour"] >= 23:
        reasons.append(
            "Unusual Transaction Time"
        )


    if data["Previous_Fraud"] == 1:
        reasons.append(
            "Previous Fraud History"
        )


    if data["Weekend"] == 1:
        reasons.append(
            "Weekend Transaction"
        )


    if len(reasons) == 0:

        reasons.append(
            "Normal Transaction Pattern"
        )


    return reasons