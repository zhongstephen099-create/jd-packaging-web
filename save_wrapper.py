import sys
import os
import subprocess

# Path to workctl
workctl_path = r'C:\Users\Administrator\.accio\accounts\7072767832\plugins\data\cli-tools\plugins\alibaba-com-seller-assistant\tools\workctl\versions\0.1.16\prefix\node_modules\@accio-ai\cli\node_modules\@accio-ai\cli-win32-x64\workctl.exe'

# Add script directory to PYTHONPATH
script_dir = r'C:\Users\Administrator\.accio\accounts\7072767832\plugins\installed\alibaba-com-seller-assistant\subagents\alibaba-chat-and-analysis\scripts\seller-reception-sop-builder'
sys.path.append(script_dir)

# Path to the real script
real_script = os.path.join(script_dir, 'save_reception_strategy.py')

def run_save(file_path, dry_run=True):
    args = [real_script, file_path]
    if dry_run:
        args.append('--dry-run')
    else:
        args.append('--confirmed')
    
    # We need to ensure the script uses our workctl_path. 
    # Since we can't easily modify the script's internal constant, 
    # and env var PATH isn't working, we'll try to set the env var WORKCTL_PATH if the script supports it, 
    # or rely on the fact that we can't fix it and hope it finds it if we add it to PATH here.
    
    env = os.environ.copy()
    env['PATH'] = os.path.dirname(workctl_path) + os.pathsep + env['PATH']
    env['PYTHONPATH'] = script_dir
    
    # Run the script
    result = subprocess.run([sys.executable, 'save_reception_strategy.py'] + args[1:], env=env, cwd=script_dir, capture_output=True, text=True, encoding='utf-8')
    return result.stdout, result.stderr

files = [
    r'C:\Users\Administrator\.accio\accounts\7072767832\agents\DID-D464A3-24D464A3U1777285-9594-306989\project\download\reception_strategies_new\精典印刷\询盘开场\SKILL.md',
    r'C:\Users\Administrator\.accio\accounts\7072767832\agents\DID-D464A3-24D464A3U1777285-9594-306989\project\download\reception_strategies_new\精典印刷\商品报价\SKILL.md',
    r'C:\Users\Administrator\.accio\accounts\7072767832\agents\DID-D464A3-24D464A3U1777285-9594-306989\project\download\reception_strategies_new\精典印刷\物流\SKILL.md',
    r'C:\Users\Administrator\.accio\accounts\7072767832\agents\DID-D464A3-24D464A3U1777285-9594-306989\project\download\reception_strategies_new\精典印刷\工艺引导\SKILL.md'
]

print("Dry-run results:")
for f in files:
    out, err = run_save(f, dry_run=True)
    print(f"File: {f}")
    if out: print(f"Output: {out}")
    if err: print(f"Error: {err}")
