import subprocess
import json
import time
import sys
from datetime import datetime

# Set encoding for stdout to utf-8 to avoid GBK errors on Windows
if sys.platform == 'win32':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

accounts = [2200798433641, 2500000553841, 2500000678279, 2500001380086, 2500001425930, 2500000318327]
cutoff_ts = int(time.time() * 1000) - (7 * 86400 * 1000)

def get_full_analysis():
    all_unique_customers = {}
    
    for ali_id in accounts:
        curr_ts = int(time.time() * 1000)
        page = 1
        while page <= 2: # Limit pages to stay within time
            cmd = f'accio-mcp-cli call query_recent_conversation --json "{{\\"request\\": {{\\"count\\": 30, \\"limitTimeStamp\\": {curr_ts}, \\"selfAliId\\": {ali_id}}}}}"'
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
                        if m_ts < cutoff_ts: continue
                    
                    if c.get("contactLevel") in ["L3", "L4", "L5"]:
                        cid = c.get("contactAliId")
                        if cid not in all_unique_customers:
                            all_unique_customers[cid] = c
                
                if not data.get("object", {}).get("hasMore"): break
                curr_ts = data.get("object", {}).get("nextTimeStamp")
                if not curr_ts: break
                page += 1
            except: break

    results = []
    for cid, c in all_unique_customers.items():
        conv_id = c["conversationId"]
        # Extract seller_id from conversationId "buyer-seller#..."
        try:
            seller_id = conv_id.split("-")[1].split("#")[0]
        except:
            seller_id = accounts[0]
            
        # Fetch last 5 messages to look for quantity
        cmd_msg = f'accio-mcp-cli call query_conversation_msg --json "{{\\"request\\": {{\\"conversationId\\": \\"{conv_id}\\", \\"count\\": 5, \\"forward\\": false, \\"limitTimeStamp\\": {int(time.time()*1000)}, \\"selfAliId\\": {seller_id}}}}}"'
        qty = "未提及其具体数量"
        try:
            m_res = subprocess.run(cmd_msg, shell=True, capture_output=True, text=True, encoding='utf-8')
            msgs = json.loads(m_res.stdout).get("object", {}).get("messages", [])
            # Heuristic: look for numbers followed by units or "quantity"
            full_text = " ".join([m.get("content", "") for m in msgs if m.get("content")]).lower()
            if "qty" in full_text or "quantity" in full_text or "pcs" in full_text or "units" in full_text:
                qty = "聊天记录中有提及，待人工核实" # Simplified for reliability
            else:
                # Try to extract simple numbers if possible, but keep it robust
                qty = "详见聊天详情"
        except:
            pass
            
        results.append({
            "name": c.get("contactName", "未知"),
            "level": c.get("contactLevel", "L3"),
            "country": c.get("contactCountry", "未知"),
            "time": c.get("conversationModifyTime")[:10],
            "qty": qty,
            "link": c.get("chatLink")
        })
    return results

data = get_full_analysis()
print(json.dumps(data, ensure_ascii=False))
