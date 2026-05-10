import re


def extract_values(text):

    patterns = {
        "Vitamin D": r"Vitamin D-Total\s*:\s*(\d+\.?\d*)",
        "Hemoglobin": r"Haemoglobin\s*:?\s*(\d+\.?\d*)",
        "RBC Count": r"Total RBC Count\s*:?\s*(\d+\.?\d*)",
        "WBC Count": r"Total Leucocytes \(WBC\) Count\s*:?\s*(\d+)",
        "Platelet Count": r"Platelet Count\s*:?\s*(\d+)",
        "MCV": r"MCV\s*:?\s*(\d+\.?\d*)",
        "MCH": r"MCH\s*:?\s*(\d+\.?\d*)",
        "MCHC": r"MCHC\s*:?\s*(\d+\.?\d*)",
        "Neutrophils": r"Neutrophils\s*:?\s*(\d+)",
        "Lymphocytes": r"Lymphocytes\s*:?\s*(\d+)",
    }

    values = {}

    for name, pattern in patterns.items():
        match = re.search(pattern, text, re.IGNORECASE)

        if match:
            values[name] = float(match.group(1))

    return values


def generate_summary(values):

    summary = []

    if "Vitamin D" in values:
        vitamin_d = values["Vitamin D"]

        if vitamin_d < 20:
            summary.append("⚠️ Vitamin D is LOW.")
        elif vitamin_d < 30:
            summary.append("🟡 Vitamin D is insufficient.")
        else:
            summary.append("✅ Vitamin D level is normal.")

    if "Hemoglobin" in values:
        hb = values["Hemoglobin"]

        if hb < 12:
            summary.append("⚠️ Hemoglobin is slightly low.")
        else:
            summary.append("✅ Hemoglobin is normal.")

    if "WBC Count" in values:
        wbc = values["WBC Count"]

        if wbc > 10000:
            summary.append("⚠️ WBC count is high.")
        else:
            summary.append("✅ WBC count is normal.")

    if "Platelet Count" in values:
        platelets = values["Platelet Count"]

        if platelets < 150000:
            summary.append("⚠️ Platelet count is low.")
        else:
            summary.append("✅ Platelet count is normal.")

    return summary


def explain_results(values):

    explanations = []

    if "Vitamin D" in values:
        vitamin_d = values["Vitamin D"]

        if vitamin_d < 20:
            explanations.append(
                "Your Vitamin D is low. This may cause tiredness, body pains, weak bones, or low immunity."
            )

        elif vitamin_d < 30:
            explanations.append(
                "Your Vitamin D is slightly insufficient. More sunlight and healthy diet may help."
            )

        else:
            explanations.append(
                "Your Vitamin D level looks healthy."
            )

    if "Hemoglobin" in values:
        hb = values["Hemoglobin"]

        if hb < 12:
            explanations.append(
                "Hemoglobin is slightly low which may indicate mild anemia."
            )

        else:
            explanations.append(
                "Hemoglobin level is within healthy range."
            )

    if "Platelet Count" in values:
        explanations.append(
            "Platelet count looks normal."
        )

    return explanations