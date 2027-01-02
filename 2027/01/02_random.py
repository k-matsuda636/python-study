import random

STR = {
    "元気": [
        "いいね！張り切っていこう！",
        "おお！いい感じ！",
        "{name}、いい感じじゃん！",
    ],

    "眠い": [
        "あらら、少し仮眠を取ろう！",
        "寝不足？",
        "頑張ってるんだね",
    ],

    "寒い": [
        "暖かくしよう！",
        "確かにちょっと寒いかも...",
        "なにか着こもう！",
    ],
}

def ai (text):
    print(f"AI:{text}")

def response(status, name):
    for keyword, templates in STR.items():
        if keyword in status:
            reply = random.choice(templates)
            return reply.format(name=name)
    return f"{name}は今「{status}」なんだ！"

ai("ようこそ！あなたの名前は？")
name = input("あなた:")
ai(f"{name}！あなたは今どんな状態？")
while True:
    status = input("あなた:")
    if status == "終了":
        ai("今日も1日、頑張ろう！")
        break
    else:
        ai(response(status, name))