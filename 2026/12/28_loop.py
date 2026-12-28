print("AI:こんにちは！あなたの名前を教えてください。")
name = input("あなた:")
print(f"AI:{name}さん、何か話しかけてください！（「終了」で終わります）")
while True:
    message = input("あなた:")

    if message == "終了":
        print("AI:またね！")
        break
    elif message == "元気":
        print("AI:いいですね！")
    else:
        print(f"AI:「{message}」ですね。")