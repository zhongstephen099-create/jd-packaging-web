import subprocess
import json
import time
from datetime import datetime

accounts = [2200798433641, 2500000553841, 2500000678279, 2500001380086, 2500001425930, 2500000318327]
# 7 days ago
cutoff_ts = int(time.time() * 1000) - (7 * 86400 * 1000)

def get_l3_list(ali_id):
    curr_ts = int(time.time() * 1000)
    collected = []
    page = 1
    while page <= 3: # Limit to 3 pages per account to avoid timeout, usually enough for 7 days
        cmd = f'accio-mcp-cli call query_recent_conversation --json "{{\\"request\\": {{\\"count\\": 50, \\"limitTimeStamp\\": {curr_ts}, \\"selfAliId\\": {ali_id}}}}}"'
        try:
            result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
            if result.returncode != 0: break
            data = json.loads(result.stdout)
            convs = data.get("object", {}).get("conversations", [])
            if not convs: break
            
            for c in convs:
                m_time_str = c.get("conversationModifyTime")
                if m_time_str:
                    m_ts = int(datetime.fromisoformat(m_time_str.replace("Z", "+00:00")).timestamp() * 1000)
                    if m_ts < cutoff_ts: return collected # Stop if we reach older messages
                
                if c.get("contactLevel") in ["L3", "L4", "L5"]:
                    collected.append(c)
            
            if not data.get("object", {}).get("hasMore"): break
            curr_ts = data.get("object", {}).get("nextTimeStamp")
            if not curr_ts: break
            page += 1
        except: break
    return collected

final_list = []
for acc in accounts:
    final_list.extend(get_l3_list(acc))

# De-duplicate
seen = set()
unique = []
for c in final_list:
    cid = c.get("contactAliId")
    if cid not in seen:
        seen.add(cid)
        unique.append(c)

print(json.dumps(unique, ensure_ascii=False))
