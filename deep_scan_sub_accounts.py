import subprocess
import json
import time
import sys
from datetime import datetime

# Set encoding
if sys.platform == 'win32':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

# The 5 sub-accounts specifically requested for deeper check
target_accounts = [2500000553841, 2500000678279, 2500001380086, 2500001425930, 2500000318327]
cutoff_ts = int(time.time() * 1000) - (7 * 86400 * 1000)

def deep_scan_sub_accounts():
    new_findings = []
    seen_cids = set() # Avoid duplicates within this run
    
    for ali_id in target_accounts:
        curr_ts = int(time.time() * 1000)
        page = 1
        # Deep scan up to 10 pages per account to ensure no omission
        while page <= 10:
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
                            # If we hit an old conversation, we can stop scanning this account
                            page = 999 
                            break
                    
                    if c.get("contactLevel") in ["L3", "L4", "L5"]:
                        cid = c.get("contactAliId")
                        if cid not in seen_cids:
                            seen_cids.add(cid)
                            new_findings.append({
                                "name": c.get("contactName", "未知"),
                                "level": c.get("contactLevel"),
                                "country": c.get("contactCountry"),
                                "time": c.get("conversationModifyTime"),
                                "seller": ali_id,
                                "tags": c.get("tags", [])
                            })
                
                if not data.get("object", {}).get("hasMore") or page >= 10: break
                curr_ts = data.get("object", {}).get("nextTimeStamp")
                if not curr_ts: break
                page += 1
            except Exception as e:
                # Silently fail for one page/account and move on
                break
                
    return new_findings

results = deep_scan_sub_accounts()
with open("l3_full_list.json", "w", encoding="utf-8") as f:
    json.dump(results, f, ensure_ascii=False, indent=2)
print(f"Saved {len(results)} customers to l3_full_list.json")
