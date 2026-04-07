import random, string

# генерирует пароль
pw = "".join(random.choice(string.ascii_letters + string.digits + string.punctuation)
             for _ in range(int(input("Length: "))))

# проверяет силу
if len(pw) < 8:
    strength = "Weak"
elif len(pw) < 12:
    strength = "Medium"
else:
    strength = "Strong"

print("Password:", pw)
print("Strength:", strength)