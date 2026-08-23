def login_check(login, password):
    if login == "admin" and password == "1234":
        print("\nAcesso permitido!")
        return True

    print("\nAcesso negado!")
    print("Tente novamente!")
    return False


def search_clients(name):
    for register in clients:
        if register["nome"] == name:
            return register

    print("\nCliente não encontrado!")
    print("Por favor, tente novamente!")
    return None


clients = [
    {
        "id": 1,
        "nome": "Maria Silva",
        "telefone": "31 99999-9999",
        "procedimento": "Limpeza de pele"
    },
    {
        "id": 2,
        "nome": "João Santos",
        "telefone": "31 98888-8888",
        "procedimento": "Microagulhamento"
    },
    {
        "id": 3,
        "nome": "Ana Costa",
        "telefone": "31 97777-7777",
        "procedimento": "Drenagem Linfática"
    },
    {
        "id": 4,
        "nome": "Pedro Oliveira",
        "telefone": "31 96666-6666",
        "procedimento": "Massagem Relaxante"
    }
]


procedimentos = [
    "Limpeza de pele",
    "Microagulhamento",
    "Drenagem Linfática",
    "Massagem Relaxante"
]


print("-" * 30)

login = input("Por favor, digite seu login: ")
password = input("Por favor, digite sua senha: ")

print("-" * 30)

check_result = login_check(login, password)


if check_result:

    while True:

        choice = input(
            "\nBem-vindo ao BD Clínica"
            "\nEscolha uma opção de consulta"
            "\n(1) Consultar procedimentos disponíveis"
            "\n(2) Consultar cadastros"
            "\n(3) Sair"
            "\nDigite sua opção: "
        )

        if choice == "1":

            print("\nProcedimentos disponíveis:")

            for procedimento in procedimentos:
                print(f"- {procedimento}")

        elif choice == "2":

            name = input(
                "Digite o nome do cliente que deseja consultar: "
            )

            client = search_clients(name)

            if client:
                print("\nCliente encontrado com sucesso!")
                print(f"ID: {client['id']}")
                print(f"Nome: {client['nome']}")
                print(f"Telefone: {client['telefone']}")
                print(f"Procedimento: {client['procedimento']}")

        elif choice == "3":

            print("\nBanco de dados encerrado!")
            break

        else:

            print("\nOpção inválida!")





 