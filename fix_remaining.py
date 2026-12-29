import re

def fix_remaining(path):
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()

    # 'Simulate Vert Jump' was inside the upload form, line 263.
    content = re.sub(r'<button onclick="runQuickSimulation\(\'vertical\'\)"[^>]*>[\s\n]*Simulate Vert Jump[\s\n]*</button>', '', content, flags=re.IGNORECASE)

    # Opportunity 2 text
    content = content.replace('Focuses on horizontal/vertical kinetic conversion.', 'Focuses on horizontal kinetic conversion.')

    # JS athleteData assignments
    content = re.sub(r'document\.getElementById\(\'stat-vert-val\'\)\.textContent = data\.jump_height_cm;', '', content)
    content = re.sub(r'athleteData\.vert_history\.push\(data\.jump_height_cm\);', '', content)
    content = re.sub(r'if \(athleteData\.vert_history\.length > 7\) athleteData\.vert_history\.shift\(\);', '', content)
    
    # drawBoundingOverlay sportType checks
    content = content.replace("ctx.strokeStyle = sportType === 'vertical' ? '#00ffcc' : '#00b4d8';", "ctx.strokeStyle = '#00b4d8';")
    content = content.replace("ctx.fillText('APEX TRACKED: + ' + (sportType === 'vertical' ? '86.4cm' : '6.82m'), bx, by - 6);", "ctx.fillText('APEX TRACKED: + 6.82m', bx, by - 6);")
    
    # overviewChart dataset 1
    content = re.sub(r'label: \'Vertical Jump \(cm\)\',[\s\n]*data: athleteData\.vert_history,[\s\n]*borderColor: \'#00ffcc\',[\s\n]*backgroundColor: \'rgba\(0, 255, 204, 0\.08\)\',[\s\n]*tension: 0\.35,[\s\n]*fill: true,[\s\n]*pointBackgroundColor: \'#00ffcc\',[\s\n]*pointRadius: 4,[\s\n]*borderWidth: 2', 'label: \'Long Jump (m)\',\n                    data: athleteData.long_history,\n                    borderColor: \'#00b4d8\',\n                    backgroundColor: \'rgba(0, 180, 216, 0.08)\',\n                    tension: 0.35,\n                    fill: true,\n                    pointBackgroundColor: \'#00b4d8\',\n                    pointRadius: 4,\n                    borderWidth: 2', content)

    # progress chart dataset 1
    content = re.sub(r'\{[\s\n]*label: \'Vertical Jump Apex \(cm\)\',[\s\n]*data: athleteData\.vert_history,[\s\n]*borderColor: \'#00ffcc\',[\s\n]*backgroundColor: \'rgba\(0, 255, 204, 0\.1\)\',[\s\n]*tension: 0\.3,[\s\n]*pointRadius: 4,[\s\n]*borderWidth: 2,[\s\n]*yAxisID: \'y\'[\s\n]*\},', '', content)
    # y-axis for vertical
    content = re.sub(r'y: \{[\s\n]*position: \'left\',[\s\n]*grid: \{ color: \'rgba\(255, 255, 255, 0\.04\)\' \},[\s\n]*ticks: \{ color: \'#00ffcc\' \},[\s\n]*title: \{ display: true, text: \'Vertical \(cm\)\', color: \'#00ffcc\' \}[\s\n]*\},', '', content)
    
    # candidate switcher updates
    content = content.replace("athleteData.long_dist = cand.vert_cm;", "athleteData.long_dist = cand.long_m;")
    content = re.sub(r'athleteData\.vert_history = cand\.history_vert;\n', '', content)
    content = re.sub(r'document\.getElementById\(\'stat-vert-val\'\)\.textContent = cand\.vert_cm;\n', '', content)
    content = re.sub(r'document\.getElementById\(\'perf-vert-score\'\)\.textContent = cand\.vert_cm \+ \' cm\';\n', '', content)
    content = re.sub(r'document\.getElementById\(\'vert-bar-fill\'\)\.style\.width = Math\.min\(100, \(cand\.vert_cm \/ 95\) \* 100\) \+ \'%\';\n', '', content)
    content = re.sub(r'overviewChartInstance\.data\.datasets\[0\]\.data = cand\.history_vert;\n', '', content)
    content = re.sub(r'progressChartInstance\.data\.datasets\[0\]\.data = cand\.history_vert;\n', '', content)
    content = content.replace("progressChartInstance.data.datasets[1].data = cand.history_long;", "progressChartInstance.data.datasets[0].data = cand.history_long;")

    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)

fix_remaining(r'c:\Users\rithw\OneDrive\Desktop\sports\templates\athlete_dashboard.html')
