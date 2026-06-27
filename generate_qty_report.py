import subprocess
import json
import time
import sys
import re
from datetime import datetime

if sys.platform == 'win32':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

accounts = [2200798433641, 2500000553841, 2500000678279, 2500001380086, 2500001425930, 2500000318327]
cutoff_ts = int(time.time() * 1000) - (7 * 86400 * 1000)

def extract_qty(text):
    text = text.lower()
    # Patterns: 100pcs, quantity 50, 200 units, qty: 10, buy 500, etc.
    patterns = [
        r'(\d+)\s*(?:pcs|piece|unit|set|pair|box|kg|ton|meter|lot|bag)',
        r'(?:qty|quantity|amount|total|volume)\s*(?::|is|=)?\s*(\d+)',
        r'buy\s*(\d+)',
        r'order\s*(\d+)',
        r'need\s*(\d+)'
    ]
    matches = []
    for p in patterns:
        m = re.findall(p, text)
        if m: matches.extend(m)
    return list(set(matches))

def run_task():
    all_customers = {}
    
    for ali_id in accounts:
        curr_ts = int(time.time() * 1000)
        page = 1
        while page <= 5:
            cmd = f'accio-mcp-cli call query_recent_conversation --json "{{\\"request\\": {{\\"count\\": 50, \\"limitTimeStamp\\": {curr_ts}, \\"selfAliId\\": {ali_id}}}}}"'
            try:
                res = subprocess.run(cmd, shell=True, capture_output=True, text=True, encoding='utf-8')
                if res.returncode != 0: break
                data = json.loads(res.stdout)
                convs = data.get("object", {}).get("conversations", [])
                if not convs: break
                
                for c in convs:
                    m_time_str = c.get("conversationModifyTime")
                    if m_time_str:
                        m_ts = int(datetime.fromisoformat(m_time_str.replace("Z", "+00:00")).timestamp() * 1000)
                        if m_ts < cutoff_ts: 
                            page = 999
                            break
                    
                    if c.get("contactLevel") in ["L3", "L4", "L5"]:
                        cid = c.get("contactAliId")
                        if cid not in all_customers:
                            all_customers[cid] = c
                
                if not data.get("object", {}).get("hasMore"): break
                curr_ts = data.get("object", {}).get("nextTimeStamp")
                if not curr_ts: break
                page += 1
            except: break

    report = []
    # Limit to top 20 for analysis if too many to avoid timeout, but let's try all
    for cid, c in all_customers.items():
        conv_id = c.get("conversationId")
        seller_id = conv_id.split("-")[1].split("#")[0] if "-" in conv_id else accounts[0]
        
        # Get messages
        msg_cmd = f'accio-mcp-cli call query_conversation_msg --json "{{\\"request\\": {{\\"conversationId\\": \\"{conv_id}\\", \\"count\\": 10, \\"forward\\": false, \\"limitTimeStamp\\": {int(time.time()*1000)}, \\"selfAliId\\": {seller_id}}}}}"'
        qty_found = "待核实"
        try:
            m_res = subprocess.run(msg_cmd, shell=True, capture_output=True, text=True, encoding='utf-8')
            msgs = json.loads(m_res.stdout).get("object", {}).get("messages", [])
            full_text = " ".join([m.get("content", "") for m in msgs if m.get("content")])
            qtys = extract_qty(full_text)
            if qtys:
                qty_found = ", ".join(qtys)
        except: pass
        
        report.append({
            "name": c.get("contactName", "未知"),
            "level": c.get("contactLevel"),
            "country": c.get("contactCountry"),
            "qty": qty_found,
            "time": c.get("conversationModifyTime")[:10]
        })
    
    with open("l3_quantity_report.json", "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
    print(f"Processed {len(report)} customers.")

run_task()
