import json
import os

session_id = "f972ad46"
file_path = f"alibaba_session_{session_id}.json"

# Full data from the query_recent_conversation (I'll extract the needed parts)
# Note: I am manually selecting a few for this exercise.
raw_json_path = r'C:\Users\Administrator\.accio\accounts\7072767832\agents\DID-D464A3-24D464A3U1777285-9594-306989\agent-core\tool-results\DID-D464A3-24D464A3U1777285-9594-306989_CID-91767832U1779247-627F16-6244-06F224\bash_d1fa8737-1459-447d-91a7-b73ad488cfc8.txt'

with open(raw_json_path, 'r', encoding='utf-8') as f:
    raw_data = json.load(f)

conversations = raw_data['object']['conversations']
selected_names = ["Eric Cirignano", "hasi lee", "Dahin Al sinan"]
buyers = {}

for c in conversations:
    if c['contactName'] in selected_names:
        buyers[c['conversationId']] = {
            "contactName": c['contactName'],
            "contactAliId": c['contactAliId'],
            "contactCountry": c.get('contactCountry', 'US'),
            "chatLink": c.get('chatLink', ''),
            "latestMessage": {
                "content": "", # To be filled after fetching msgs
                "sendTime": c['latestMessage']['sendTime'],
                "senderAliId": c['latestMessage']['senderAliId'],
                "timestamp": c['latestMessage']['timestamp']
            },
            "unreadMessageCount": c.get('unreadMessageCount', 0),
            "hasUnread": c.get('hasUnread', False)
        }

data = {
    "session_id": session_id,
    "buyers": buyers
}

with open(file_path, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print(f"Session file {file_path} updated with {len(buyers)} buyers.")
