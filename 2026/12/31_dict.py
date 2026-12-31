REPLIES = {
    "眠い": "{name}さん、無理しないで！",
    "元気": "{name}さん、いいですね！",
    "空腹": "{name}さん、何か食べます？",
    "寒い": "{name}さん、暖かくしてください。",
    "疲れた": "{name}さん、ゆっくり休んでください！",
}

def ai(text):
    print (f"AI:{text}")

def response(status,name):
    if status in REPLIES:
        return REPLIES[status].format(name=name)
    else:
        return f"{name}さんは今「{status}」ですね。"

ai("ようこそ！あなたの名前を教えてください！")
name = input("あなた:")
ai(f"{name}さん！よろしくお願いします！今の状態を教えてください！")
while True:
    status = input("あなた:")
    if status == "終了":
        ai("お疲れ様です！今日も1日頑張りましょう！")
        break
    else:
        ai(response(status,name))