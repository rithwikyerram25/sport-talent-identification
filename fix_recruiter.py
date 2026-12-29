import re

def fix_remaining(path):
    with open(path, 'r', encoding='utf-8') as f:
        c = f.read()

    c = re.sub(r'<!-- Top Performer Cards: Vertical \(default visible\) -->.*?<!-- Top Performer Cards: Long Jump \(hidden by default\) -->', '<!-- Top Performer Cards: Long Jump -->', c, flags=re.DOTALL)
    c = re.sub(r'<option value="Vertical Jump">Vertical Jump</option>\s*', '', c)
    
    # Also I saw in JS:
    # function switchPerformersTab
    # that failed to replace properly earlier, let's fix it if it's there
    c = re.sub(r'function switchPerformersTab\(type, btn\) \{.*?\}', '''function switchPerformersTab(type, btn) {
        document.querySelectorAll('.perf-tab-btn').forEach(b => b.className = 'perf-tab-btn px-4 py-1.5 rounded font-semibold text-scout-muted hover:text-white');
        btn.className = 'perf-tab-btn px-4 py-1.5 rounded font-bold text-scout-cyan bg-scout-dark border border-scout-cyan/30';
        document.getElementById('performers-long-grid').classList.remove('hidden');
    }''', c, flags=re.DOTALL)
    
    # Check for any rogue {{ ath.vert_cm }} somewhere
    c = re.sub(r'\{\{ ath\.vert_cm \}\}', '', c)

    with open(path, 'w', encoding='utf-8') as f:
        f.write(c)

fix_remaining(r'c:\Users\rithw\OneDrive\Desktop\sports\templates\recruiter_dashboard.html')
