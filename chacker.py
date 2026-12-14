import re

def check_password_strength(password):
    score = 0
    feedback = []

    if len(password) >= 8:
        score += 1
    else:
        feedback.append("Kamida 8 ta belgidan iborat bo'lishi kerak.")

    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Kamida bitta katta harf (A-Z) qo'shing.")

    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Kamida bitta kichik harf (a-z) qo'shing.")

    if re.search(r"\d", password):
        score += 1
    else:
        feedback.append("Kamida bitta raqam (0-9) qo'shing.")

    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1
    else:
        feedback.append("Kamida bitta maxsus belgi (!@#$...) qo'shing.")

    levels = {
        0: "Juda zaif ❌",
        1: "Juda zaif ❌",
        2: "Zaif ⚠️",
        3: "O'rtacha 🟡",
        4: "Kuchli 🟢",
        5: "Juda kuchli 🛡️"
    }

    return levels[score], feedback

if __name__ == "__main__":
    print("=== Password Strength Checker ===")
    pwd = input("Tekshirish uchun parol kiriting: ")
    strength, tips = check_password_strength(pwd)
    print(f"\nNatija: {strength}")
    if tips:
        print("Tavsiyalar:")
        for tip in tips:
            print(f"- {tip}")
