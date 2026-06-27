import sys
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
import json
import os
import collections
import re

message_files = [
    'data/chat_messages_6bac2232_2026-06-16_2026-06-23.json',
    'data/chat_messages_all_2026-05-25_2026-06-24.json',
    'data/chat_messages_self_2026-06-17_2026-06-24.json'
]

all_convs = {}
for fpath in message_files:
    if os.path.exists(fpath):
        try:
            with open(fpath, 'r', encoding='utf-8') as f:
                data = json.load(f)
                for c in data.get('conversations', []):
                    cid = c['conversationId']
                    if cid not in all_convs:
                        all_convs[cid] = c
                    else:
                        existing_msgs = {m['time']: m for m in all_convs[cid].get('messages', [])}
                        for m in c.get('messages', []):
                            existing_msgs[m['time']] = m
                        all_convs[cid]['messages'] = sorted(existing_msgs.values(), key=lambda x: x['time'])
        except Exception as e:
            print(f"Error reading {fpath}: {e}")

product_rules = {
    'Rigid Box': r'rigid|setup|sturdy',
    'Makeup/Cosmetic Box': r'makeup|cosmetic|beauty|skincare|lipstick|eyeliner',
    'Gift/PR Box': r'gift|pr box|presentation|luxury',
    'Food Box': r'food|chocolate|bakery|cake|candy',
    'Magnetic Box': r'magnetic|magnet',
    'Drawer Box': r'drawer|sliding',
    'Corrugated/Mailer': r'corrugated|mailer|shipping box|mailing'
}

churn_rules = {
    'Price (价格高/预算不符)': r'expensive|price too high|budget|cheaper|discount|lower price|cost',
    'MOQ (起订量高)': r'moq|minimum|small quantity|only need 50|only need 100|too many',
    'Lead time (交期长)': r'lead time|delivery|shipping time|arrive|too long|urgent|rush',
    'Sampling (打样问题)': r'sample fee|custom sample|sampling',
    'Payment (支付问题)': r'payment method|paypal|bank transfer|fee',
    'Design/Spec (规格限制)': r'size|dimension|logo|design|color|material|printing|cannot make'
}

intent_keywords = [r'quote', r'price', r'sample', r'order', r'quantity', r'interested']

product_counts = collections.Counter()
churn_counts = collections.Counter()
high_intent_leads = []

for cid, conv in all_convs.items():
    msgs = conv.get('messages', [])
    buyer_msgs = [m['text'] for m in msgs if m.get('from') == 'buyer' and m.get('text')]
    buyer_text = ' '.join(buyer_msgs).lower()
    all_text = ' '.join([m['text'] for m in msgs if m.get('text')]).lower()
    
    found_products = []
    for prod, pattern in product_rules.items():
        if re.search(pattern, all_text):
            found_products.append(prod)
            product_counts[prod] += 1
    
    found_churns = []
    for category, pattern in churn_rules.items():
        if re.search(pattern, buyer_text):
            found_churns.append(category)
            churn_counts[category] += 1
            
    level = conv.get('contactLevel', 'L0')
    is_high_intent = False
    if level in ['L3', 'L4']:
        is_high_intent = True
    elif any(re.search(kw, buyer_text) for kw in intent_keywords):
        is_high_intent = True
        
    is_converted = False
    if 'payment success' in all_text or 'i paid' in buyer_text or 'payment done' in buyer_text:
        is_converted = True
    if 'cardtype":9' in all_text.replace(' ', '') and ('paid' in all_text or 'success' in all_text):
        is_converted = True

    if is_high_intent and not is_converted:
        high_intent_leads.append({
            'name': conv.get('contactName'),
            'country': conv.get('country'),
            'level': level,
            'products': ', '.join(found_products) if found_products else 'Other',
            'churns': ', '.join(found_churns) if found_churns else 'Waiting follow-up',
            'lastTime': conv.get('lastActiveTime')
        })

print(json.dumps({
    'total_analyzed': len(all_convs),
    'product_distribution': dict(product_counts),
    'churn_distribution': dict(churn_counts),
    'high_intent_leads': sorted(high_intent_leads, key=lambda x: x['lastTime'], reverse=True)[:15]
}, ensure_ascii=False, indent=2))
