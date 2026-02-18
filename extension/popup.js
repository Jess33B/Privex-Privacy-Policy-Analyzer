document.getElementById("analyzeBtn").addEventListener("click", async () => {
    const [tab] = await chrome.tabs.query({ active: true, currentWindow: true });

    const url = tab.url;

    const response = await fetch("http://127.0.0.1:5000/analyze", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ url: url })
    });

    const result = await response.json();

    if (result.data) {
        displayList("dataCollected", result.data.data_collected);
        displayList("sharedWith", result.data.shared_with);
        displayList("purpose", result.data.purpose);

        document.getElementById("riskLevel").textContent =
            result.risk.risk_level + " (Score: " + result.risk.risk_score + ")";
            
        document.getElementById("summary").textContent = result.summary;
    }
});

function displayList(elementId, items) {
    const list = document.getElementById(elementId);
    list.innerHTML = "";

    items.forEach(item => {
        const li = document.createElement("li");
        li.textContent = item;
        list.appendChild(li);
    });
}
document.getElementById("graphBtn").addEventListener("click", async () => {
    const [tab] = await chrome.tabs.query({ active: true, currentWindow: true });
    const url = tab.url;

    chrome.tabs.create({
        url: `graph.html?url=${encodeURIComponent(url)}`
    });
});

