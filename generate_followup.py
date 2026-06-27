import urllib.parse
import json

# 话术定义 (纯文本，不带任何 Markdown 的 * 或 _ 符号，规避阿里后台乱码)

# 1. Raul Fermin 话术 (US/VE)
# 策略：兑现承诺提供 4-in-1 包装渲染图，主动推进 WhatsApp 沟通。
# 纯英文话术：
raul_msg_en = (
    "Hi Raul, Stephen here from JD Printing! I have created the custom mock-ups of your 4-in-1 packaging set "
    "(external shipping box + internal luxury box + bubble poly mailers + plastic bags) as promised. "
    "I also added your WhatsApp (+584142362493). Should I send the design renderings there, or would you "
    "prefer to view them here on Alibaba?"
)
raul_msg_cn = (
    "嗨 Raul，我是 JD Printing 的 Stephen！我已经按照承诺为您做好了 4 合 1 包装套装（外瓦楞箱 + 内彩盒 + "
    "气泡袋 + 塑料袋）的定制设计效果图。我也已经添加了您的 WhatsApp (+584142362493)。请问我是把效果图发到 "
    "WhatsApp 上，还是您更倾向于直接在阿里国际站上查看？"
)

# 2. Julianny Nuñez 话术 (ES)
# 策略：无压力留白后的温柔破冰，询问其假发品牌 GODDESS HAIR BLACK PROUD 的品牌注册进度，并主动提供免费的刀模图（Die-cut line）。
# 纯英文话术 (买家惯用英文沟通)：
julianny_msg_en = (
    "Hello Julianny, hope you are having a wonderful week! Stephen here from JD Printing. "
    "I was just thinking about your luxury hair extension packaging project. How is the brand "
    "registration going for GODDESS HAIR BLACK PROUD? I hope everything is moving forward smoothly! "
    "To help you save some preparation time, our design team has prepared the free die-cut line (40x25x6 cm) "
    "for your matte black magnetic box. Would you like me to send it over so your designer can test your logo placement?"
)
julianny_msg_cn = (
    "你好 Julianny，祝您这周愉快！我是 JD Printing 的 Stephen。我刚刚在整理您的奢华假发包装盒项目。请问 "
    "GODDESS HAIR BLACK PROUD 的品牌注册进展得顺利吗？祝一切都顺利推进！为了帮您节省准备时间，我们的设计团队 "
    "已经为您的 40x25x6 cm 黑色哑光磁吸盒制作好了免费的刀模图。需要我现在发给您，让您的设计师测试一下 Logo 摆放效果吗？"
)

# 3. Asjad Scents 话术 (AE)
# 策略：不只冷冰冰问尺寸，主动提供中东市场高端香水盒的开箱仪式感定制方案（高克重特种纸 + 烫金/UV + 磁吸开合 + 专属 EVA 衬垫）并邀请浏览目录。
# 纯英文话术：
asjad_msg_en = (
    "Hello! Welcome to JD Printing, Stephen here. For luxury perfume brands in the Middle East, "
    "we specialize in custom rigid paperboard boxes with high-end premium features, such as thick textured paper, "
    "gold hot stamping, magnetic flip closures, and custom protective EVA velvet foam inserts. "
    "To help you find the perfect concept, would you like me to send you some of our successful bespoke perfume packaging "
    "design cases and our catalog to browse through? I would be glad to share them!"
)
asjad_msg_cn = (
    "您好！欢迎来到 JD Printing，我是 Stephen。针对中东的高端奢华香水品牌，我们专注于定制具有高端质感的硬纸板礼盒， "
    "如高克重特种纹理纸、烫金/烫银、磁吸翻盖开合以及定制的 EVA 天鹅绒保护内衬。为了帮助您找到完美的设计灵感， "
    "需要我为您发送一些我们近期成功的香水包装定制案例以及我们的产品目录供您浏览吗？非常乐意为您分享！"
)

# 获取 recent_conv.json 中的基础链接
with open("recent_conv.json", "r", encoding="utf-8") as f:
    data = json.load(f)

conversations = data["object"]["conversations"]

links = {}
for conv in conversations:
    ali_id = str(conv["contactAliId"])
    if ali_id in ["133266831580", "1507548258580", "4500073577196"]:
        links[ali_id] = {
            "name": conv["contactName"],
            "base_link": conv["chatLink"]
        }

# 拼接和 URL 编码
print("=== GENERATED LINKS ===")

# Raul
raul_link = links["133266831580"]["base_link"] + "&replyContent=" + urllib.parse.quote(raul_msg_en)
print(f"Raul Link: {raul_link}")

# Julianny
julianny_link = links["1507548258580"]["base_link"] + "&replyContent=" + urllib.parse.quote(julianny_msg_en)
print(f"Julianny Link: {julianny_link}")

# Asjad
asjad_link = links["4500073577196"]["base_link"] + "&replyContent=" + urllib.parse.quote(asjad_msg_en)
print(f"Asjad Link: {asjad_link}")
