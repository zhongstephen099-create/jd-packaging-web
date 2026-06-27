import json
import re
import collections

def extract_qty_info(messages):
    patterns = [
        r'(\d+)\s*(?:pcs|piece|unit|set|pair|box|kg|ton|meter|lot|bag|item|units|pieces|boxes|sets|pairs|items)',
        r'(?:qty|quantity|amount|total|volume)\s*(?::|is|=)?\s*(\d+)',
        r'buy\s*(\d+)',
        r'order\s*(\d+)',
        r'need\s*(\d+)',
        r'moq\s*(?:of|is)?\s*(\d+)',
        r'(\d+)\s*moq'
    ]
    
    qtys = []
    # Join all messages to find quantity in context
    full_text = " ".join([m.get("text", "") for m in messages if m.get("text")]).lower()
    
    for p in patterns:
        m = re.findall(p, full_text)
        if m:
            qtys.extend([int(x) for x in m if x.isdigit()])
    
    # Heuristic for product: look for words that look like products in messages
    # Often the first message from buyer mentions the product or it's in a quote (not available here)
    # We'll just look for nouns or common product keywords if we had a list, 
    # but for now we'll just take the first meaningful word or "Product"
    product = "Unknown Product"
    for m in messages:
        if m.get("from") == "buyer" and m.get("text"):
            t = m.get("text").strip()
            if len(t) > 5:
                # Simple heuristic: if there's a word like "box", "bag", "cup", etc.
                product_keywords = ["box", "bag", "cup", "bottle", "case", "packaging", "glass", "container", "label", "sticker"]
                for pk in product_keywords:
                    if pk in t.lower():
                        product = pk.capitalize()
                        break
                if product != "Unknown Product": break
    
    if not qtys:
        return None, product
    
    # Return the maximum quantity mentioned (often buyers ask for multiple or sellers mention MOQ)
    # Actually, we should try to find the buyer's intended quantity.
    # If a buyer says "I need 500", and seller says "MOQ is 1000", we should ideally pick 500.
    # But without complex NLP, taking the max of detected numbers near keywords is a safe bet for "High Intent".
    return max(qtys), product

import os
import glob

def analyze():
    main_file_path = 'data/chat_messages_6bac2232_2026-06-16_2026-06-23.json'
    temp_msgs_dir = 'data/.temp_msgs/'
    
    all_conversations = []
    seen_ids = set()
    
    # Load main file
    if os.path.exists(main_file_path):
        try:
            with open(main_file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
                for conv in data.get("conversations", []):
                    cid = conv.get("conversationId")
                    if cid and cid not in seen_ids:
                        all_conversations.append(conv)
                        seen_ids.add(cid)
                start_date = data.get("meta", {}).get("startDate", "Unknown")
                end_date = data.get("meta", {}).get("endDate", "Unknown")
        except Exception as e:
            print(f"Error reading main file: {e}")
            start_date, end_date = "Unknown", "Unknown"
    else:
        start_date, end_date = "Unknown", "Unknown"

    # Load temp files
    temp_files = glob.glob(os.path.join(temp_msgs_dir, "conv_*.json"))
    for tf in temp_files:
        try:
            with open(tf, 'r', encoding='utf-8') as f:
                conv = json.load(f)
                cid = conv.get("conversationId")
                if cid and cid not in seen_ids:
                    all_conversations.append(conv)
                    seen_ids.add(cid)
        except Exception as e:
            pass

    total_convs = len(all_conversations)
    
    intervals = {
        "<100": [],
        "100~500": [],
        "500~1000": [],
        "1000~5000": [],
        "5000~10000": [],
        ">10000": []
    }
    
    unspecified_count = 0
    all_quantities = []
    
    for conv in all_conversations:
        qty, product = extract_qty_info(conv.get("messages", []))
        buyer_name = conv.get("contactName", "Unknown")
        country = conv.get("country", "")
        
        if qty is None or qty == 0:
            unspecified_count += 1
            continue
            
        all_quantities.append(qty)
        
        # Categorize
        cat = ""
        if qty < 100: cat = "<100"
        elif qty <= 500: cat = "100~500"
        elif qty <= 1000: cat = "500~1000"
        elif qty <= 5000: cat = "1000~5000"
        elif qty <= 10000: cat = "5000~10000"
        else: cat = ">10000"
        
        intervals[cat].append({
            "name": buyer_name,
            "qty": qty,
            "product": product,
            "country": country
        })

    # Prepare results
    results = {
        "summary": {
            "total_conversations": total_convs,
            "analyzed_period": f"{start_date} to {end_date}",
            "unspecified_qty_count": unspecified_count,
            "unspecified_qty_percentage": f"{(unspecified_count / total_convs * 100):.2f}%" if total_convs > 0 else "0%"
        },
        "stats": {
            "max_qty": max(all_quantities) if all_quantities else 0,
            "min_qty": min(all_quantities) if all_quantities else 0,
            "avg_qty": sum(all_quantities) / len(all_quantities) if all_quantities else 0
        },
        "intervals": {}
    }
    
    for label, buyers in intervals.items():
        count = len(buyers)
        percentage = (count / total_convs * 100) if total_convs > 0 else 0
        results["intervals"][label] = {
            "count": count,
            "percentage": f"{percentage:.2f}%",
            "representatives": buyers[:3]
        }
        
    print(json.dumps(results, indent=2, ensure_ascii=False))

if __name__ == "__main__":
    analyze()
