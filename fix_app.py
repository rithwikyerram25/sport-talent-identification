import re
with open("app.py", "r", encoding="utf-8") as f:
    content = f.read()

content = content.replace("\"Vertical Jump\"", "\"Long Jump\"")
content = content.replace("\'Vertical Jump\'", "\'Long Jump\'")

# Remove vertical fields
content = re.sub(r"\"vert_cm\": [0-9\.]+,\s*", "", content)
content = re.sub(r"\"history_vert\": \[[0-9\., ]+\],\s*", "", content)

# Keep hang_time, power, takeoff_vel for Long Jump if they are used, but they were mostly vertical. 
# We'll just remove them to be safe if they're vertical specific, wait, Long Jump template might use them. Let's look at template later.

# Remove analyze_vertical_jump and fallback_vertical_calculation entirely
content = re.sub(r"def analyze_vertical_jump\(filepath\):[\s\S]*?def analyze_long_jump", "def analyze_long_jump", content)
content = re.sub(r"def fallback_vertical_calculation\([\s\S]*?def analyze_long_jump", "def analyze_long_jump", content)

# update get_top_performers
content = re.sub(r"vert = sorted\(\[a for a in ATHLETES if a\['sport'\] == 'Long Jump'\], key=lambda x: x\['vert_cm'\], reverse=True\)\n\s+", "", content)
content = content.replace("return {'vertical': vert, 'long': long}", "return {'long': long}")

with open("app.py", "w", encoding="utf-8") as f:
    f.write(content)
print("app.py updated")
