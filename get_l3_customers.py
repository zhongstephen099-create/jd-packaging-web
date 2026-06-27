import subprocess
import json
import time
from datetime import datetime

accounts = [2200798433641, 2500000553841, 2500000678279, 2500001380086, 2500001425930, 2500000318327]
cutoff_ts = int(time.time() * 1000) - (7 * 86400 * 1000)

all_l3_plus_customers = []

def get_conversations(ali_id):
    curr_ts = int(time.time() * 1000)
    has_more = True
    collected = []
    
    while has_more:
        cmd = f'accio-mcp-cli call query_recent_conversation --json "{{\\"request\\": {{\\"count\\": 50, \\"limitTimeStamp\\": {curr_ts}, \\"selfAliId\\": {ali_id}}}}}"'
        try:
            result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
            if result.returncode != 0:
                break
            
            data = json.loads(result.stdout)
            convs = data.get("object", {}).get("conversations", [])
            if not convs:
                break
                
            for c in convs:
                # Check modify time
                m_time_str = c.get("conversationModifyTime") # ISO format
                if m_time_str:
                    m_ts = int(datetime.fromisoformat(m_time_str.replace("Z", "+00:00")).timestamp() * 1000)
                    if m_ts < cutoff_ts:
                        has_more = False
                        break
                
                level = c.get("contactLevel")
                if level in ["L3", "L4", "L5"]:
                    collected.append(c)
            
            # Check hasMore and nextTimeStamp
            has_more = data.get("object", {}).get("hasMore", False)
            curr_ts = data.get("object", {}).get("nextTimeStamp")
            if not curr_ts:
                has_more = False
                
        except Exception:
            break
    return collected

for acc in accounts:
    all_l3_plus_customers.extend(get_conversations(acc))

# De-duplicate by contactAliId
unique_customers = {c["contactAliId"]: c for c in all_l3_plus_customers}.values()

# Now fetch messages for each to find "quantity"
results = []
for c in unique_customers:
    conv_id = c["conversationId"]
    ali_id = c["conversationId"].split("-")[1].split("#")[0] # Best guess from data format
    # Re-extract ali_id from conversationId which is "buyerId-sellerId#..."
    seller_id = conv_id.split("-")[1].split("#")[0]
    
    cmd = f'accio-mcp-cli call query_conversation_msg --json "{{\\"request\\": {{\\"conversationId\\": \\"{conv_id}\\", \\"count\\": 10, \\"forward\\": false, \\"limitTimeStamp\\": {int(time.time()*1000)}, \\"selfAliId\\": {seller_id}}}}}"'
    try:
        msg_result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
        msgs = json.loads(msg_result.stdout).get("object", {}).get("messages", [])
        content = " ".join([m.get("content", "") for m in msgs if m.get("content")])
        results.append({
            "name": c.get("contactName"),
            "country": c.get("contactCountry"),
            "level": c.get("contactLevel"),
            "time": c.get("conversationModifyTime"),
            "messages": content
        })
    except:
        results.append({
            "name": c.get("contactName"),
            "country": c.get("contactCountry"),
            "level": c.get("contactLevel"),
            "time": c.get("conversationModifyTime"),
            "messages": "Error fetching"
        })

print(json.dumps(results, ensure_ascii=False))
