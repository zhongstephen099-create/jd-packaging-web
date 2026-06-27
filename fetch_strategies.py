import sys
import os
import subprocess

# Path to workctl
workctl_path = r'C:\Users\Administrator\.accio\accounts\7072767832\plugins\data\cli-tools\plugins\alibaba-com-seller-assistant\tools\workctl\versions\0.1.16\prefix\node_modules\@accio-ai\cli\node_modules\@accio-ai\cli-win32-x64\workctl.exe'

def run_workctl(args):
    cmd = [workctl_path] + args
    result = subprocess.run(cmd, capture_output=True)
    if result.returncode != 0:
        print(f"Error: {result.stderr.decode('utf-8', errors='ignore')}")
        return None
    return result.stdout.decode('utf-8', errors='ignore')

data = run_workctl(['icbu', 'tm', 'list-reception-strategies', '--scene-type', 'AUTO_RECEPTION', '--format', 'json'])
if data:
    with open('strategies_fixed.json', 'w', encoding='utf-8') as f:
        f.write(data)
    print("Successfully saved to strategies_fixed.json")
