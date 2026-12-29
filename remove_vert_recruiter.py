import re

def process_recruiter(path):
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # 1. Update grid cols for stats
    content = content.replace('<div class="grid grid-cols-2 lg:grid-cols-4 gap-4">', '<div class="grid grid-cols-1 lg:grid-cols-3 gap-4">')
    
    # 2. Remove National Best Vert Jump card
    content = re.sub(r'<div class="glass-panel p-5 rounded-xl border border-scout-border">\s*<p class="text-\[11px\] text-scout-muted uppercase font-mono">National Best Vert Jump</p>.*?</div>\s*</div>\s*<!-- National Leaderboard Preview -->', '</div>\n\n                <!-- National Leaderboard Preview -->', content, flags=re.DOTALL)
    
    # 3. Leaderboard preview
    content = content.replace('<div class="grid grid-cols-1 lg:grid-cols-2 gap-6">', '<div class="grid grid-cols-1 gap-6">')
    content = re.sub(r'<!-- Vertical Top 3 Preview -->.*?<!-- Long Jump Top 3 Preview -->', '<!-- Long Jump Top 3 Preview -->', content, flags=re.DOTALL)
    
    # 4. Top Performers Toggle
    content = re.sub(r'<button onclick="switchPerformersTab\(\'vert\', this\)" id="perf-tab-vert"[^>]*>Vertical Jump</button>', '', content)
    content = content.replace('<button onclick="switchPerformersTab(\'long\', this)" id="perf-tab-long" class="perf-tab-btn px-4 py-1.5 rounded font-semibold text-scout-muted hover:text-white">Long Jump</button>', '<button onclick="switchPerformersTab(\'long\', this)" id="perf-tab-long" class="perf-tab-btn px-4 py-1.5 rounded font-bold text-scout-cyan bg-scout-dark border border-scout-cyan/30">Long Jump</button>')
    
    # 5. performers-vert-grid
    content = re.sub(r'<!-- Top Performer Cards: Vertical \(default visible\) -->.*?<!-- Top Performer Cards: Long Jump -->', '<!-- Top Performer Cards: Long Jump -->', content, flags=re.DOTALL)
    content = content.replace('<div id="performers-long-grid" class="space-y-4 hidden">', '<div id="performers-long-grid" class="space-y-4">')
    
    # 6. Roster headers and rows
    content = re.sub(r'<th class="px-5 py-3">Vertical</th>', '', content)
    content = re.sub(r'<td class="px-5 py-3 text-scout-neon font-bold font-mono">\{\{ ath\.vert_cm \}\} cm</td>', '', content)
    
    # 7. Sector/Regional View
    content = re.sub(r'<span class="text-xs font-mono px-2 py-1 rounded border border-scout-border text-scout-muted">\s*Top: \{\{ ath_list\|sort\(attribute=\'vert_cm\', reverse=True\)\|first\|attr\(\'vert_cm\'\) \}\} cm Vert\s*</span>', '', content, flags=re.DOTALL)
    content = re.sub(r'<div>\s*<p class="text-\[9px\] text-scout-muted font-mono uppercase">Vert</p>\s*<p class="text-sm font-bold text-scout-neon font-mono">\{\{ ath\.vert_cm \}\}cm</p>\s*</div>', '', content, flags=re.DOTALL)
    content = re.sub(r'<div class="bg-scout-dark rounded p-2">\s*<p class="text-\[9px\] text-scout-muted uppercase font-mono">Vert</p>\s*<p class="text-sm font-bold text-scout-neon">\{\{ ath\.vert_cm \}\} cm</p>\s*</div>', '', content, flags=re.DOTALL)
    content = re.sub(r'<div class="bg-scout-dark rounded p-2">\s*<p class="text-\[9px\] text-scout-muted uppercase font-mono">Vert</p>\s*<p class="sport-title text-lg text-scout-neon">\{\{ ath\.vert_cm \}\}cm</p>\s*</div>', '', content, flags=re.DOTALL)
    
    # change grid-cols-3 and grid-cols-4 since we removed a column
    content = content.replace('<div class="grid grid-cols-3 gap-2 mt-3 text-center">', '<div class="grid grid-cols-2 gap-2 mt-3 text-center">')
    content = content.replace('<div class="grid grid-cols-3 gap-2 text-center">', '<div class="grid grid-cols-2 gap-2 text-center">')
    content = content.replace('<div class="grid grid-cols-4 gap-3 text-center mb-4">', '<div class="grid grid-cols-3 gap-3 text-center mb-4">')
    
    # 8. Dossier Modal
    content = re.sub(r'<div class="bg-scout-dark p-3 rounded border border-scout-border text-center">\s*<p class="text-\[10px\] text-scout-muted uppercase font-mono">Vertical Apex</p>.*?</div>', '', content, flags=re.DOTALL)
    
    # 9. switchPerformersTab
    js_func = r'''function switchPerformersTab\(type, btn\) \{
        document\.querySelectorAll\('\.perf-tab-btn'\)\.forEach\(b => b\.className = 'perf-tab-btn px-4 py-1\.5 rounded font-semibold text-scout-muted hover:text-white'\);
        if \(type === 'vert'\) \{
            btn\.className = 'perf-tab-btn px-4 py-1\.5 rounded font-bold text-scout-neon bg-scout-dark border border-scout-neon/30';
            document\.getElementById\('performers-vert-grid'\)\.classList\.remove\('hidden'\);
            document\.getElementById\('performers-long-grid'\)\.classList\.add\('hidden'\);
        \} else \{
            btn\.className = 'perf-tab-btn px-4 py-1\.5 rounded font-bold text-scout-cyan bg-scout-dark border border-scout-cyan/30';
            document\.getElementById\('performers-long-grid'\)\.classList\.remove\('hidden'\);
            document\.getElementById\('performers-vert-grid'\)\.classList\.add\('hidden'\);
        \}
    \}'''
    
    new_js_func = '''function switchPerformersTab(type, btn) {
        document.querySelectorAll('.perf-tab-btn').forEach(b => b.className = 'perf-tab-btn px-4 py-1.5 rounded font-semibold text-scout-muted hover:text-white');
        btn.className = 'perf-tab-btn px-4 py-1.5 rounded font-bold text-scout-cyan bg-scout-dark border border-scout-cyan/30';
        document.getElementById('performers-long-grid').classList.remove('hidden');
    }'''
    
    content = re.sub(js_func, new_js_func, content, flags=re.DOTALL)

    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)

process_recruiter(r'c:\Users\rithw\OneDrive\Desktop\sports\templates\recruiter_dashboard.html')
