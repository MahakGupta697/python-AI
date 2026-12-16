print("Hello! I am AI Bot.What's your name: ")
name=input()
print(f"Nice to meet you,{name}!")
print("How are you felling today? (good/bad): ")
mood=input().lower()

if mood=="good":
    print("i'm glad to hear that!")
elif mood=="bad":
    print("I'm sorry to hear that.Hope things get better soon.")

print(f"it was nice chatting with you {name}:Goodbye!")