TALK = {
    "元気":"いいね！張り切っていこう！",
    "眠い":"あらら、少し仮眠をとろう！",
    "疲れた":"今日は無理せずゆっくり行こう。",
    "やる気が出ない":"30秒だけでも何か手を付けてみよう！",
    "お腹すいた":"僕もお腹がすいてきたよ。",
    "寒い":"暖かくするかお風呂に入ろう！",
}

def ai(text):
    print(f"AI:{text}")

def response(status,name):
    for keyword, template in TALK.items():
        if keyword in status:
            return template
    return f"{name}は今「{status}」なんだ！"

ai("ようこそ！あなたの名前を教えてください！")
name = input("あなた:")
ai(f"お疲れさま、{name}!今はどんな気分？")

while True:
    status = input("あなた:")
    if status == "終了":
        ai("よし！今日も1日がんばって！")
        break
    else:
        ai(response(status,name))