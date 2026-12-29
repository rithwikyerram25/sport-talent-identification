import re
with open("app.py", "r", encoding="utf-8") as f:
    content = f.read()

# fix simulate_analysis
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
content = re.sub(r"@app\.route\('/simulate_analysis', methods=\['POST'\]\)\s*\ndef simulate_analysis\(\):[\s\S]*?(?=@app\.route\('/upload_video')", new_sim + "\n", content)

# fix upload_video
new_up = """@app.route('/upload_video', methods=['POST'])
def upload_video():
    if 'video' not in request.files:
        return jsonify({"error": "No video file provided"}), 400
    file = request.files['video']
    if file.filename == '':
        return jsonify({"error": "No selected file"}), 400
    if file:
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        try:
            ref_size = float(request.form.get('ref_size', 1.0) or 1.0)
            ref_pixels = float(request.form.get('ref_pixels', 100.0) or 100.0)
            result = analyze_long_jump(filepath, ref_size, ref_pixels)
        finally:
            if os.path.exists(filepath):
                try:
                    os.remove(filepath)
                except:
                    pass
        return jsonify(result)
"""
content = re.sub(r"@app\.route\('/upload_video', methods=\['POST'\]\)\s*\ndef upload_video\(\):[\s\S]*?(?=@app\.route\('/test-supabase')|$)", new_up + "\n", content)

# fix recruiter_dashboard route's top_vert
content = re.sub(r"top_vert = sorted\([\s\S]*?reverse=True\s*\)", "", content)
content = re.sub(r"top_vert=top_vert,", "", content)
content = re.sub(r"a\.get\(\"sport\"\)\s*==\s*\"Vertical Jump\"[\s\S]*?and\s+", "", content) # clean up if anything broke

with open("app.py", "w", encoding="utf-8") as f:
    f.write(content)
print("done app routes")
