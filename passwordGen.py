import secrets, string

chars = string.ascii_letters + string.digits + string.punctuation
while True:
    user_input = input("длина пароля (по умолчанию 16, нажмите enter): ").strip()
    if user_input == "":
        length = 16
        break
    try:
        length = int(user_input)
        if length < 1:
            print("длина должна быть больше 0")
            continue
        break
    except ValueError:
        print("пожалуйста, введите корректное число")
pwd = ''.join(secrets.choice(chars) for _ in range(length))
print("пароль: ", pwd)