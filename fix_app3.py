import re
with open("app.py", "r", encoding="utf-8") as f:
    content = f.read()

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
content = re.sub(r"@app\.route\('/upload_video', methods=\['POST'\]\)[\s\S]*?(?=@app\.route\('/test-supabase'\)|$)", new_up + "\n", content)

content = re.sub(r"top_vert\s*=\s*sorted\([\s\S]*?reverse=True\n\s*\)", "", content)
content = re.sub(r"top_vert=top_vert,", "", content)
with open("app.py", "w", encoding="utf-8") as f:
    f.write(content)
print("done app routes")
