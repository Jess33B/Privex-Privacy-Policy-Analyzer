from nltk.tokenize import sent_tokenize

def split_sentences(text):
    sentences = sent_tokenize(text)
    return sentences[:50]  # limit for simplicity


def simple_extract(sentences):
    data = {
        "data_collected": [],
        "shared_with": [],
        "purpose": []
    }

    for s in sentences:
        s = s.lower()

        if "collect" in s:
            data["data_collected"].append("personal data")

        if "share" in s or "third party" in s:
            data["shared_with"].append("third parties")

        if "use" in s or "purpose" in s:
            data["purpose"].append("service improvement")

    return data
