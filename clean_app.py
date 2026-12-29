import re
with open("app.py", "r", encoding="utf-8") as f:
    content = f.read()

content = content.replace("Highest recorded vertical", "Highest recorded distance")
content = content.replace("top_vert=[],\n", "")
content = content.replace("top_vert=top_vert,", "")
content = content.replace("sport: \"Vertical Jump\"", "sport: \"Long Jump\"")
content = content.replace("'Vertical Jump'", "'Long Jump'")
content = content.replace("\"Vertical Jump\"", "\"Long Jump\"")

# Check if simulate_analysis needs replacing
new_sim = """@app.route('/simulate_analysis', methods=['POST'])
def simulate_analysis():
    data = request.get_json() or {}
    dist = round(random.uniform(6.35, 7.12), 2)
    return jsonify({
        "jump_distance_m": dist,
        "horizontal_vel_ms": round(dist / 0.80, 2),
        "pixels_per_meter": 128.5,
        "percentile": "94.8th Percentile National",
        "status": "success",
        "method": "Real-time Telemetry Simulator"
    })
"""
if "if sport_type == 'vertical':" in content:
    content = re.sub(r"@app\.route\('/simulate_analysis', methods=\['POST'\]\)\s*\ndef simulate_analysis\(\):[\s\S]*?(?=@app\.route\('/upload_video')", new_sim + "\n", content)

with open("app.py", "w", encoding="utf-8") as f:
    f.write(content)
print("app.py cleaned")
