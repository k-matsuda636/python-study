def ai (text):
    print (f"AI:{text}")

def you (user):
    return f"あなた:{user}"

def response (status, name):
    if status == "眠い":
        return f"{name}さん、無理しないで！"
    elif status =="元気":
        return f"{name}さん、いいですね！"
    else:
        return f"{name}さんは今「{status}」ですね。"

ai("ようこそ！あなたの名前を教えてください。")
name = input(you(""))
while True:
    ai("今のあなたの状態は？")
    status = input(you(""))
    if status =="終了":
        ai("お疲れ様です！今日も頑張りましょう！")
        break
    else:
        ai(response(status, name))
