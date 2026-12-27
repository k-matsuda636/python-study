user1 = "AI"
user2 = "あなた"
print(f"{user1}:こんにちは！あなたの名前を教えてください。")
name = input(f"{user2}:")
print(f"{user1}:{name}さん、今日の気分はどうですか？（元気 / 眠い など）")
status = input(f"{user2}:")
if status == "元気":
    print(f"{user1}:いいですね、{name}さん！その調子で頑張りましょう！")

elif status == "眠い":
    print(f"{user1}:あらら、{name}さん！今日は無理せず行きましょう！")

else:
    print(f"{user1}:{name}さんは今「{status}」なんですね。教えてくれてありがとう！")
