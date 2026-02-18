from flask import Flask, request, jsonify
from flask_cors import CORS
from scraper import get_policy_text
from extractor import split_sentences, simple_extract, calculate_risk_score, simplify_policy



app = Flask(__name__)
CORS(app)  # allows Chrome extension to access backend

@app.route("/analyze", methods=["POST"])
def analyze():
    try:
        data = request.json
        url = data.get("url")

        if not url:
            return jsonify({"error": "No URL provided"}), 400

        # Step 1: Scrape privacy policy text
        text = get_policy_text(url)

        if not text:
            return jsonify({"error": "Failed to extract text"}), 500

        # Step 2: Process sentences
        sentences = split_sentences(text)

        # Step 3: Extract structured info (free version)
        extracted_data = simple_extract(sentences)
        
        # Calculate risk score
        risk = calculate_risk_score(extracted_data)

        # Generate simplified explanation
        simple_summary = simplify_policy(extracted_data, risk)

        return jsonify({
            "status": "success",
            "data": extracted_data,
            "risk": risk,
            "summary": simple_summary
            
        })

        
    

    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/graph", methods=["POST"])
def graph():
    data = request.json
    url = data.get("url")

    # Step 1: Extract text
    text = get_policy_text(url)

    if not text:
        return jsonify({"nodes": [], "edges": []})

    # Step 2: NLP extraction
    sentences = split_sentences(text)
    extracted_data = simple_extract(sentences)

    # REMOVE DUPLICATES using set()
    unique_data = list(set(extracted_data.get("data_collected", [])))
    unique_third = list(set(extracted_data.get("shared_with", [])))
    unique_purpose = list(set(extracted_data.get("purpose", [])))

    # Base nodes
    nodes = [
        {"id": "User", "label": "User"},
        {"id": "Website", "label": "Website"}
    ]

    edges = [
        {"from": "User", "to": "Website", "label": "Provides Data"}
    ]

    # Data collected nodes
    for d in unique_data:
        nodes.append({"id": f"data_{d}", "label": d})
        edges.append({"from": "Website", "to": f"data_{d}", "label": "Collects"})

    # Third party nodes
    for t in unique_third:
        nodes.append({"id": f"third_{t}", "label": t})
        edges.append({"from": "Website", "to": f"third_{t}", "label": "Shares With"})

    # Purpose nodes
    for p in unique_purpose:
        nodes.append({"id": f"purpose_{p}", "label": p})
        edges.append({"from": "Website", "to": f"purpose_{p}", "label": "Used For"})

    return jsonify({
        "nodes": nodes,
        "edges": edges
    })


if __name__ == "__main__":
    app.run(debug=True, port=5000)
