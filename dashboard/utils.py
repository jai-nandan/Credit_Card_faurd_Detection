def get_risk_level(risk):

    if risk < 20:
        return "🟢 SAFE"

    elif risk < 40:
        return "🟡 LOW RISK"

    elif risk < 60:
        return "🟠 MEDIUM RISK"

    elif risk < 80:
        return "🔴 HIGH RISK"

    else:
        return "🚨 CRITICAL"


def get_reasons(data):

    reasons = []

    if data["Amount"] > 30000:
        reasons.append("Large Transaction Amount")

    if data["International"] == 1:
        reasons.append("International Transaction")

    if data["Hour"] < 5:
        reasons.append("Late Night Transaction")

    if data["Previous_Fraud"] == 1:
        reasons.append("Previous Fraud History")

    if data["Weekend"] == 1:
        reasons.append("Weekend Transaction")

    if len(reasons) == 0:
        reasons.append("Normal Transaction Pattern")

    return reasons