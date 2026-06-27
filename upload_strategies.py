import sys
import os
import subprocess
import re

# Path to workctl
workctl_path = r'C:\Users\Administrator\.accio\accounts\7072767832\plugins\data\cli-tools\plugins\alibaba-com-seller-assistant\tools\workctl\versions\0.1.16\prefix\node_modules\@accio-ai\cli\node_modules\@accio-ai\cli-win32-x64\workctl.exe'

files = [
    r'C:\Users\Administrator\.accio\accounts\7072767832\agents\DID-D464A3-24D464A3U1777285-9594-306989\project\download\reception_strategies_new\精典印刷\询盘开场\SKILL.md',
    r'C:\Users\Administrator\.accio\accounts\7072767832\agents\DID-D464A3-24D464A3U1777285-9594-306989\project\download\reception_strategies_new\精典印刷\商品报价\SKILL.md',
    r'C:\Users\Administrator\.accio\accounts\7072767832\agents\DID-D464A3-24D464A3U1777285-9594-306989\project\download\reception_strategies_new\精典印刷\物流\SKILL.md',
    r'C:\Users\Administrator\.accio\accounts\7072767832\agents\DID-D464A3-24D464A3U1777285-9594-306989\project\download\reception_strategies_new\精典印刷\工艺引导\SKILL.md'
]

def parse_md(path):
    with open(path, 'r', encoding='utf-8') as f:
        text = f.read()
    
    # Simple frontmatter parser
    match = re.match(r'^---\s*\n(.*?)\n---\s*\n(.*)$', text, re.DOTALL)
    if not match:
        return None
    
    fm_text = match.group(1)
    content = match.group(2).strip()
    
    fm = {}
    for line in fm_text.split('\n'):
        if ':' in line:
            k, v = line.split(':', 1)
            fm[k.strip()] = v.strip()
            
    return fm, content

for p in files:
    parsed = parse_md(p)
    if not parsed:
        print(f"Failed to parse {p}")
        continue
        
    fm, content = parsed
    
    cmd = [
        workctl_path, 'icbu', 'tm', 'save-reception-strategy',
        '--topic', fm.get('name'),
        '--description', fm.get('description'),
        '--sceneType', fm.get('sceneType', 'AUTO_RECEPTION'),
        '--content', content,
        '--format', 'json'
    ]
    if fm.get('strategyId'):
        cmd.extend(['--strategyId', fm.get('strategyId')])
        
    print(f"Uploading topic: {fm.get('name')} (ID: {fm.get('strategyId')})")
    res = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8')
    if res.returncode == 0:
        print(f"Success: {res.stdout.strip()}")
    else:
        print(f"Error: {res.stderr.strip()}")
