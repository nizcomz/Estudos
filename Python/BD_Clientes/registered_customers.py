import json

def load_clients():
    with open("BD_Clientes/clients.json", "r", encoding="utf-8") as file:
        clients = json.load(file)
    return clients


def search_clients(name, clients):
    for register in clients:
        if register["nome"].lower().replace(" ", "") == name.lower().replace(" ", ""):
            return register
    print("\nCliente não encontrado!")
    print("Por favor, tente novamente!")
    return None
    
def add_client(name, phone, procedure, clients):
    with open("BC_Clientes/clients.json", "w", encoding="utf-8" as file:)
        name
