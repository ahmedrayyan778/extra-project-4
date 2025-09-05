import random

print("🏴‍☠️ Welcome to Treasure Hunt! 🪙")
print("Choose: left, right or straight")

while True:
    choice = input("Your path: ").lower()
    if choice not in ["left", "right", "straight"]:
        print("Invalid move!")
        continue

    event = random.choice(["treasure", "monster", "empty"])
    if event == "treasure":
        print("💰 You found treasure! You win!")
        break
    elif event == "monster":
        print("👹 A monster got you... Game Over!")
        break
    else:
        print("🌲 The path is empty, keep going...")
