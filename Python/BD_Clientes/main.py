from login_check import login_check
from registered_customer import load_clients, search_clients, add_client

clients = load_clients()

procedimentos = [
    "Design de sobrancelha",
    "Limpeza de pele",
    "Peeling de diamante",
    "Peeling químico",
    "Microagulhamento",
    "Endermologia",
    "Massagem redutora",
    "Massagem relaxante",
    "Lipoenzimática",
    "Drenagem linfática"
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
            "\n(4) Cadastrar novo atendimento"
            "\n(3) Sair"
            "\nDigite sua opção: "
        )

        if choice == "1":
            print("\nProcedimentos disponíveis:")
            for procedimento in procedimentos:
                print(f"- {procedimento}")

        elif choice == "2":
            name = input("Digite o nome do cliente que deseja consultar: ")
            client = search_clients(name, clients)
            if client:
                print("\nCliente encontrado com sucesso!")
                print(f"ID: {client['id']}")
                print(f"Nome: {client['nome']}")
                print(f"Telefone: {client['telefone']}")
                print(f"Procedimento: {client['procedimento']}")

        elif choice == "3":
            print("\nBanco de dados encerrado!")
            break

        elif choice == "4":
            name = input("Qual o nome do novo cliente ?: ")
            phone = input("Qual o telefone do cliente ?: ")
            for indice, procedimento in enumerate(procedimentos, start=1):
                print(f"{indice} - {procedimento}")
                procedure = int(input("Qual procedimento será realizado ?: "))
            print("Digite um número de acordo com o índice !!")

            if add_client(name, phone, procedure, clients):



        else:

            print("\nOpção inválida!")

