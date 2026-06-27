import subprocess
import json
import sys
import os

def call_publish():
    file_path = 'analysis_20260613_142925/result/material_analysis_result.json'
    if not os.path.exists(file_path):
        print(f"Error: {file_path} not found")
        return

    with open(file_path, 'r', encoding='utf-8') as f:
        material_data = f.read()

    # Prepare the payload
    payload = {
        "productInfoForMaterial": material_data
    }
    payload_str = json.dumps(payload)

    # Use subprocess with shell=True for Windows compatibility
    cmd = ["accio-mcp-cli", "call", "icbu_product_generate_by_material", "--json", payload_str]
    
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', shell=True)
        if result.stdout:
            print(result.stdout)
        if result.stderr:
            print(result.stderr, file=sys.stderr)
    except Exception as e:
        print(f"Execution error: {str(e)}", file=sys.stderr)

if __name__ == "__main__":
    call_publish()