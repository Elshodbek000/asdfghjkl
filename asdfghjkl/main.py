
import random
import time

player = input("Ismingizni kiriting: ")

hp = 100
gold = 0
level = 1
exp = 0

print("\n" + "=" * 35)
print("     RPG SARGUZASHT O'YINI")
print("=" * 35)

while hp > 0:
    print(f"\n👤 Qahramon: {player}")
    print(f"❤️ Jon: {hp}")
    print(f"💰 Oltin: {gold}")
    print(f"⭐ Level: {level}")
    print(f"🔥 Tajriba: {exp}")

    print("\n1. Yirtqich bilan jang")
    print("2. Oltin topish")
    print("3. Dam olish")
    print("4. Do'kon")
    print("5. O'yindan chiqish")

    tanlov = input("\nTanlang: ")

    if tanlov == "1":
        monster = random.randint(10, 40)
        print("\n⚔️ Yirtqich paydo bo'ldi!")
        print("Yirtqich kuchi:", monster)

        damage = random.randint(10, 30)
        hp -= damage

        print("Siz", damage, "zarar oldingiz!")

        if hp > 0:
            reward = random.randint(20, 50)
            gold += reward
            exp += 25

            print("🏆 G'alaba!")
            print("💰", reward, "oltin topdingiz!")

        if exp >= 100:
            level += 1
            exp = 0
            hp = min(100, hp + 20)
            print("🎉 YANGI LEVEL!")

    elif tanlov == "2":
        found = random.randint(5, 30)
        gold += found
        print("💰 Siz", found, "oltin topdingiz!")

    elif tanlov == "3":
        hp = min(100, hp + 30)
        print("❤️ Joningiz tiklandi!")

    elif tanlov == "4":
        print("\n1. Jon +30 (20 oltin)")
        print("2. Chiqish")

        shop = input("Tanlang: ")

        if shop == "1":
            if gold >= 20:
                gold -= 20
                hp = min(100, hp + 30)
                print("❤️ Jon sotib olindi!")
            else:
                print("Oltiningiz yetarli emas!")

    elif tanlov == "5":
        print("O'yin tugadi!")
        break

    else:
        print("Noto'g'ri tanlov!")

    time.sleep(1)

if hp <= 0:
    print("\n💀 Sizning jonlaringiz tugadi!")

print("\nYakuniy natija:")
print("O'yinchi:", player)
print("Level:", level)
print("Oltin:", gold)
print("Rahmat!")