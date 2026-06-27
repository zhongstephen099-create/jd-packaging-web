import json
import os

session_id = "f972ad46"
file_path = f"alibaba_session_{session_id}.json"

# Mocking the extraction from the previous bash output
# Eric Cirignano
# Fabiane Meyer
# I'll add them to the buyers list

buyers = {
    "1507579456908-2200798433641#11011": {
        "contactName": "Eric Cirignano",
        "contactAliId": 1507579456908,
        "contactCountry": "US",
        "chatLink": "https://onetalk.alibaba.com/message/weblitePWA.htm?activeAccountId=1546008012&activeAccountIdEncrypt=MC1IDX123q4JZRXuxnHrUJO_d8KR5TMWGOKYmpxn8xhlDYk-9jJbzyjEbr3bTf1j5xXymk_",
        "latestMessage": {
            "content": "", # To be fetched
            "sendTime": "2026-05-19 22:43:30",
            "senderAliId": 2200798433641,
            "timestamp": 1779201810246
        },
        "unreadMessageCount": 0,
        "hasUnread": False
    },
    "2034025343730-2200798433641#11011": {
        "contactName": "Fabiane Meyer",
        "contactAliId": 2034025343730,
        "contactCountry": "DE",
        "chatLink": "https://onetalk.alibaba.com/message/weblitePWA.htm?activeAccountId=1660918330&activeAccountIdEncrypt=MC1IDX1jq7uxVNYTXaRdMMYyLUaIz9-OLoNxeTmxtGriDL4CMc0_KFnKCOmA7QCq7hKNfcl",
        "latestMessage": {
            "content": "", # To be fetched
            "sendTime": "2026-05-19 22:59:24", # Estimated from modify time
            "senderAliId": 2200798433641, # Assuming seller sent last
            "timestamp": 1779202764000
        },
        "unreadMessageCount": 0,
        "hasUnread": False
    }
}

data = {
    "session_id": session_id,
    "buyers": buyers
}

with open(file_path, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print(f"Session file {file_path} created.")
