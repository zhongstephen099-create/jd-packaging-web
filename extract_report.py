import json
import re

def extract_info(messages):
    qty_patterns = [
        r'(\d+)\s*(pcs|units|sets|pieces|quantity|items|bags|kg|tons)',
        r'MOQ\s*(is|:)?\s*(\d+)',
        r'quantity\s*(is|:)?\s*(\d+)',
        r'order\s*(\d+)',
    ]
    
    products = []
    quantities = []
    
    for msg in messages:
        if msg['from'] == 'buyer':
            text = msg['text'].lower()
            # Try to find quantity
            for pattern in qty_patterns:
                matches = re.findall(pattern, text)
                for match in matches:
                    quantities.append(" ".join(match).strip())
            
            # Simple product extraction (this is hard without a list, but we can look for nouns after "need", "want", "for", "about")
            # For now, let's just take the first few words of the first message as a proxy or look for keywords.
            # Actually, let's just use the whole message summary if it's short.
    
    return list(set(quantities)), list(set(products))

def main():
    try:
        with open('./data/chat_messages_6bac2232_2026-06-16_2026-06-23.json', 'r', encoding='utf-8') as f:
            data = json.load(f)
    except Exception as e:
        print(f"Error loading file: {e}")
        return

    report = []
    for conv in data.get('conversations', []):
        level = conv.get('contactLevel', '未知')
        if level not in ['L3', 'L4', 'L5']:
            continue
            
        messages = conv.get('messages', [])
        if not messages:
            continue
            
        quantities, _ = extract_info(messages)
        
        # Product extraction - try to find it in the first buyer message
        product_name = "未知"
        first_buyer_msg = next((m['text'] for m in messages if m['from'] == 'buyer'), None)
        if first_buyer_msg:
            # Heuristic: product is often mentioned in the first message.
            # We'll just use a snippet or look for common words.
            product_name = first_buyer_msg[:50] + "..." if len(first_buyer_msg) > 50 else first_buyer_msg
            
        # New customer check: if messages start recently and are few
        is_new = len(messages) < 10 # Rough heuristic
        
        report.append({
            "name": conv.get('contactName', '未知'),
            "level": level,
            "qty": ", ".join(quantities) if quantities else "未提及",
            "product": product_name,
            "time": conv.get('lastActiveTime', '未知'),
            "is_new": is_new,
            "chatLink": conv.get('chatLink', '')
        })

    with open('report_result.json', 'w', encoding='utf-8') as f:
        json.dump(report, f, ensure_ascii=False, indent=2)

if __name__ == "__main__":
    main()
