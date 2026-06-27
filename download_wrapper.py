import sys
import os

# Add the script directory to sys.path
script_dir = r'C:\Users\Administrator\.accio\accounts\7072767832\plugins\installed\alibaba-com-seller-assistant\subagents\alibaba-chat-and-analysis\scripts\seller-reception-sop-builder'
sys.path.append(script_dir)

# Path to the real script
real_script = os.path.join(script_dir, 'download_reception_strategies.py')

# Override sys.argv to pass arguments to the real script
# sys.argv[0] is usually the script name
sys.argv = [real_script] + sys.argv[1:]

# Execute the real script
with open(real_script, 'rb') as f:
    code = compile(f.read(), real_script, 'exec')
    exec(code, {'__name__': '__main__', '__file__': real_script})
