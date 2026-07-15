def calculate_risk(probability):

    risk = int(probability * 100)

    if risk < 20:

        status = "SAFE"

    elif risk < 40:

        status = "LOW RISK"

    elif risk < 60:

        status = "MEDIUM RISK"

    elif risk < 80:

        status = "HIGH RISK"

    else:

        status = "CRITICAL"

    return risk, status