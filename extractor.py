from nltk.tokenize import sent_tokenize

def split_sentences(text):
    if not text:
        return []
    
    sentences = sent_tokenize(text)
    return sentences[:50]  # limit for simplicity


def simple_extract(sentences):
    data = {
        "data_collected": [],
        "shared_with": [],
        "purpose": []
    }
    data_keywords = ["email", "location", "cookie", "name", "phone", "personal information", "device information"]
    third_party_keywords = ["advertiser", "partner", "third party", "analytics", "service provider", "affiliates"]
    purpose_keywords = ["improve", "personalize", "advertising", "analytics", "security", "research", "service"]


    for s in sentences:
        s_lower = s.lower()

        for word in data_keywords:
            if word in s_lower and word not in data["data_collected"]:
                data["data_collected"].append(word)

        for word in third_party_keywords:
            if word in s_lower and word not in data["shared_with"]:
                data["shared_with"].append(word)

        for word in purpose_keywords:
            if word in s_lower and word not in data["purpose"]:
                data["purpose"].append(word)

    return data

def calculate_risk_score(data):
    score = 0
    reasons = []

    sensitive_data = ["email", "phone", "location", "personal information", "name"]
    tracking_data = ["cookie", "device information", "usage data"]

    # Check sensitive data collection
    for d in data.get("data_collected", []):
        if d.lower() in sensitive_data:
            score += 2
            reasons.append(f"Collects sensitive data: {d}")
        elif d.lower() in tracking_data:
            score += 1
            reasons.append(f"Collects tracking data: {d}")

    # Check third-party sharing
    if len(data.get("shared_with", [])) > 0:
        score += 3
        reasons.append("Shares data with third parties")

    # Check purpose (ads/analytics)
    risky_purposes = ["advertising", "analytics", "personalize"]
    for p in data.get("purpose", []):
        if p.lower() in risky_purposes:
            score += 1
            reasons.append(f"Uses data for: {p}")

    # Risk classification
    if score >= 6:
        risk_level = "HIGH"
    elif score >= 3:
        risk_level = "MEDIUM"
    else:
        risk_level = "LOW"

    return {
        "risk_score": score,
        "risk_level": risk_level,
        "reasons": reasons
    }

def simplify_policy(data, risk):
    summary = []

    if data["data_collected"]:
        summary.append(
            f"This website collects your {', '.join(data['data_collected'])}."
        )

    if data["shared_with"]:
        summary.append(
            f"Your data may be shared with {', '.join(data['shared_with'])}."
        )

    if data["purpose"]:
        summary.append(
            f"Your data is mainly used for {', '.join(data['purpose'])}."
        )

    summary.append(f"Overall Privacy Risk Level: {risk['risk_level']}.")

    if risk["risk_level"] == "HIGH":
        summary.append("This policy indicates higher privacy risk due to sensitive data collection and sharing.")
    elif risk["risk_level"] == "MEDIUM":
        summary.append("This policy shows moderate privacy risk with some data tracking.")
    else:
        summary.append("This policy shows relatively low privacy risk.")

    return " ".join(summary)

