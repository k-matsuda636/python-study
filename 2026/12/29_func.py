def ai(text):
    print(f"Ai:{text}")

def response (status):
    if status == "眠い":
        return "無理しないで！"
    elif status == "元気":
        return "いいですね！"
    else:
        return f"「{status}」ですね。"


ai("こんにちは！あなたの名前を教えてください。")
name = input("あなた:")
ai(f"こんにちは！{name}!")
while True:
    ai("今の状態を教えて！")
    status =input("あなた:")    
    if status =="終了":
        ai("今日もファイト！！")
        break
    else:
        ai (response(status))
