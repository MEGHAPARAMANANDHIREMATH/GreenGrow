from flask import Flask, request, jsonify, render_template
import json, os

app = Flask(__name__, static_folder="static", template_folder="templates")

DATA_FILE = os.path.join(os.path.dirname(__file__), "fertilizer.json")

# ✅ bilingual crop and soil names
CROPS = {
    "wheat": "Wheat (ಗೋಧಿ)",
    "rice": "Rice (ಅಕ್ಕಿ)",
    "tomato": "Tomato (ಟೊಮೆಟೊ)"
}
SOILS = {
    "red": "Red (ಕೆಂಪು ಮಣ್ಣು)",
    "black": "Black (ಕಪ್ಪು ಮಣ್ಣು)",
    "loamy": "Loamy (ಲೋಮಿ ಮಣ್ಣು)",
    "sandy": "Sandy (ಮರಳು ಮಣ್ಣು)"
}

def load_data():
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def find_suggestion(crop, soil, area_acres=None):
    data = load_data()
    crop_key = crop.strip().lower()
    soil_key = soil.strip().lower()

    if crop_key in data:
        crop_info = data[crop_key]
        base = crop_info["soils"].get(soil_key) or crop_info.get("default")
        qty_text = f"{base['qty_per_acre']} {base['unit']} per acre"
        scaled_text = qty_text
        if area_acres:
            scaled_qty = round(base["qty_per_acre"] * float(area_acres), 2)
            scaled_text = f"{scaled_qty} {base['unit']} for {area_acres} acre(s)"

        return {
            "crop": CROPS.get(crop_key, crop.title()),
            "soil": SOILS.get(soil_key, soil.title()),
            "fertilizer": base["fertilizer"],
            "quantity": scaled_text,
            "npk": base.get("npk", "N/A"),
            "eco_tip": (
                f"{base.get('eco_tip', 'Use compost and organic manure.')} "
                f"{base.get('eco_tip_kn', 'ಸಾವಯವ ಗೊಬ್ಬರ ಮತ್ತು ಕಂಪೋಸ್ಟ್ ಬಳಸಿ.')}"
            ),
            "confidence": 0.85
        }

    return {
        "crop": CROPS.get(crop_key, crop.title()),
        "soil": SOILS.get(soil_key, soil.title()),
        "fertilizer": "Balanced NPK (10:26:26) + Compost",
        "quantity": "50-100 kg compost per acre",
        "npk": "10:26:26",
        "eco_tip": "Avoid overuse of nitrogen; prefer compost. ನೈಟ್ರೋಜನ್ ಹೆಚ್ಚಾಗಿ ಬಳಸದಿರಿ; ಕಂಪೋಸ್ಟ್ ಉಪಯೋಗಿಸಿ.",
        "confidence": 0.5
    }

@app.route("/")
def index():
    return render_template("index.html", crops=CROPS, soils=SOILS)

@app.route("/api/suggest", methods=["POST"])
def suggest():
    body = request.json or {}
    crop = body.get("crop", "")
    soil = body.get("soil", "")
    area = body.get("area", "")
    area_acres = float(area) if area else None
    result = find_suggestion(crop, soil, area_acres)
    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True)
