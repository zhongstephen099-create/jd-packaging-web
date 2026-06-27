import urllib.request
import os
import socket

# Set global timeout for downloads
socket.setdefaulttimeout(60)

folder = r"C:\Users\Administrator\Desktop\护肤品插舌盒主图"
images = [
    ("01_black_gold_box", "https://sc02.alicdn.com/kf/Ad71299d1e050479ba585f358a7cc31720.png"),
    ("02_white_drawer_box", "https://sc02.alicdn.com/kf/Af78d0fcd04b844b39bc8cf846e90fe50Z.png"),
    ("03_navy_flip_box", "https://sc02.alicdn.com/kf/Aecf89eb4ae7d4a1286ed25ede96ee4219.png"),
    ("04_kraft_eco_box", "https://sc02.alicdn.com/kf/Acb9ccf09708f46acb4cf602bc3c6f6e3g.png"),
    ("05_burgundy_gold_box", "https://sc02.alicdn.com/kf/A7560018854fe44a092a36cde51f6e7be8.png"),
    ("06_green_matte_box", "https://sc02.alicdn.com/kf/Ab0b1e3a0e65543eabef7d7794fd61f5ev.png"),
    ("07_rose_gold_box", "https://sc02.alicdn.com/kf/Aeceaab6567814d13ba38a6549c62bd6fr.png"),
    ("08_lid_base_box", "https://sc02.alicdn.com/kf/A8a202be9a7154155ad1d32d886b5aa075.png"),
    ("09_all_black_uv_box", "https://sc02.alicdn.com/kf/Aceecf6dc49794318805468517a06c1a9M.png"),
    ("10_multicolor_series", "https://sc02.alicdn.com/kf/Aca0de1e12a924d358a1f76c2ba49cfa0D.png"),
    ("11_white_rose_foil", "https://sc02.alicdn.com/kf/Afd8b0dc1f29b46c98cd7cde8943ac04dc.png"),
    ("12_cream_artdeco_gold", "https://sc02.alicdn.com/kf/Ae0a4673403f34d86a1da133fe270fafcp.png"),
    ("13_pearl_cherry_blossom", "https://sc02.alicdn.com/kf/A9e4b1bb812b0453e8ec8034bbfcc2064p.png"),
    ("14_navy_rect_window", "https://sc02.alicdn.com/kf/A10ce042268c9454596104cd42e5c0e41M.png"),
    ("15_pink_round_window", "https://sc02.alicdn.com/kf/A2d619adb14804a7881921add36991d83Y.png"),
    ("16_green_arch_window", "https://sc02.alicdn.com/kf/A4d31a597f00f40e2b48b1638a9393f30C.png"),
    ("17_white_teardrop_window", "https://sc02.alicdn.com/kf/Af92e89251c3141a7bf0c978d893a2d89Z.png"),
    ("18_pastel_6color_flatlay", "https://sc02.alicdn.com/kf/Aff5c1b46780d49ccb6241061c9a877adG.png"),
    ("19_white_4piece_set", "https://sc02.alicdn.com/kf/A70f1447337064d519ab0add6a4b29ea25.png"),
    ("20_black_gold_8piece_set", "https://sc02.alicdn.com/kf/A3bdbbdaba80d4494b60bfcd0f1e70616Y.png")
]

success = 0
failed = 0

for name, url in images:
    path = os.path.join(folder, name + ".png")
    try:
        urllib.request.urlretrieve(url, path)
        print(f"OK {name}")
        success += 1
    except Exception as e:
        print(f"Failed {name}: {e}")
        failed += 1

print(f"Summary: Success: {success}, Failed: {failed}")
