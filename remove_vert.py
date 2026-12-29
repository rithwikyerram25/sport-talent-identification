import re

def process_athlete(path):
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # 1. Selector candidate switch option
    content = content.replace('({{ c.vert_cm }}cm Vert &bull; ', '(')
    
    # 2. Hero text
    content = content.replace('vertical displacement tracking and ', '')
    
    # 3. Hero simulate button
    content = content.replace("runQuickSimulation('vertical')", "runQuickSimulation('long')")
    
    # 4. Vert metric card
    content = re.sub(r'<div class="glass-panel p-5 rounded-xl border border-scout-border hover:border-scout-cyan/40 transition-colors">[\s\n]*<div class="flex justify-between items-start">[\s\n]*<span class="text-\[11px\] uppercase font-semibold text-scout-muted tracking-wider">Vertical Jump Apex</span>.*?</div>[\s\n]*</div>', '', content, flags=re.DOTALL)
    
    # 5. Overview text
    content = content.replace('Bi-weekly apex recordings for vertical jump and long jump tests', 'Bi-weekly distance recordings for long jump tests')
    
    # 6. Overview toggle
    content = re.sub(r'<button onclick="updateOverviewChart\(\'vert\'\)" id="overview-btn-vert".*?</button>', '', content, flags=re.DOTALL)
    content = content.replace('onclick="updateOverviewChart(\'long\')" id="overview-btn-long" class="px-2.5 py-1 rounded text-scout-muted font-semibold hover:text-white"', 'onclick="updateOverviewChart(\'long\')" id="overview-btn-long" class="px-2.5 py-1 rounded bg-scout-panel text-scout-cyan font-semibold"')
    
    # 7. Simulate Vert button
    content = re.sub(r'<button onclick="runQuickSimulation\(\'vertical\'\)".*?Simulate Vert Jump[\s\n]*</button>', '', content, flags=re.DOTALL)
    
    # 8. Sport Type option
    content = re.sub(r'<option value="vertical">Vertical Jump \(Height Measurement\)</option>\s*', '', content)
    
    # 9. Benchmark tier Vert
    vert_bench = r'<div>\s*<div class="flex justify-between text-xs mb-1">\s*<span class="font-semibold text-white">Vertical Jump Apex.*?</div>\s*</div>\s*</div>\s*</div>'
    content = re.sub(r'<div>\s*<div class="flex justify-between text-xs mb-1">\s*<span class="font-semibold text-white">Vertical Jump Apex.*?Olympic Pool \(88cm\+\)</span>\s*</div>\s*</div>', '', content, flags=re.DOTALL)
    
    # 10. Toggle Vert line
    content = re.sub(r'<label class="flex items-center space-x-2 cursor-pointer">\s*<input type="checkbox" id="toggle-vert-line".*?</label>', '', content, flags=re.DOTALL)
    
    # 11. Calculator
    content = content.replace('Target Vertical Jump Apex (cm)', 'Target Long Jump Distance (m)')
    content = content.replace('id="calcTargetVert"', 'id="calcTargetLong"')
    content = content.replace('value="90.0"', 'value="7.0"')
    content = re.sub(r'<span class="text-xs font-mono text-scout-muted">CM</span>', '<span class="text-xs font-mono text-scout-muted">M</span>', content)
    content = content.replace('+3.6 cm', '+0.5 m')
    
    # 12. Verified trial log (remove Vert rows)
    content = re.sub(r'<tr>\s*<td[^>]*>.*?</td>\s*<td[^>]*>Vertical Jump</td>.*?</tr>', '', content, flags=re.DOTALL)
    
    # 13. Opportunity 1 vert requirement
    content = content.replace('minimum 80cm vertical jump or ', 'minimum ')
    
    # 14. Profile
    content = content.replace('Specializing in explosive vertical jump discipline and horizontal propulsion.', 'Specializing in explosive horizontal propulsion.')
    content = content.replace('<span class="px-3 py-1 bg-scout-dark border border-scout-neon text-scout-neon rounded font-mono text-[11px]">85+ CM VERTICAL</span>', '')
    
    # JS Replacements
    content = content.replace("vert_history: [76.0, 78.5, 81.2, 83.0, 85.1, 86.4],", "")
    content = content.replace("vert_apex: 86.4,", "")
    content = content.replace("data.jump_height_cm !== undefined", "false")
    content = re.sub(r'if \(!overviewChartInstance\) return;.*?overviewChartInstance\.update\(\);\s*\}', 'if (!overviewChartInstance) return;\n        overviewChartInstance.update();\n    }', content, flags=re.DOTALL)
    content = content.replace("const showVert = document.getElementById('toggle-vert-line').checked;", "")
    content = content.replace("progressChartInstance.setDatasetVisibility(0, showVert);", "progressChartInstance.setDatasetVisibility(0, false);")
    
    # 15. Fix calc js
    content = content.replace("parseFloat(document.getElementById('calcTargetVert').value) || 90.0", "parseFloat(document.getElementById('calcTargetLong').value) || 7.0")
    content = content.replace("athleteData.vert_apex", "athleteData.long_dist")
    content = content.replace("+' cm'", "+' m'")
    
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)

process_athlete(r'c:\Users\rithw\OneDrive\Desktop\sports\templates\athlete_dashboard.html')
