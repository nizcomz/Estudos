import json


def login_check(login, password):

    with open("users.json", "r", encoding="utf-8") as file:
        users = json.load(file)

    for user in users:

        if user["login"] == login and user["password"] == password:
            print("\nAcesso permitido!")
            return True

    print("\nAcesso negado!")
    print("Tente novamente!")
    return False

    