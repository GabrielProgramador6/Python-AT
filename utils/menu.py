from tabulate import tabulate

from model.Product import Product
from service.crud import insert_items


def print_invoices(products):
    total = 0
    tabela = [["Id", "Nome", "Quantidade", "Saldo", "Total"]]
    for product in products:
        total = float(product.price) * int(product.quantity)
        tabela.append(product.return_lista())
    print(tabulate(tabela, headers="firstrow", tablefmt="fancy_grid"))

    print("Items: ", len(products))
    print("Total: ", total)

def menu(clients_quantity):
    print("Iniciar atendimento")

    list_items = []

    n = 1

    while n <= clients_quantity:
        print("Cliente", n)

        quantity_items_buy = 1
        while quantity_items_buy > 0:
            id = input("Insira o id do produto: ")

            if int(id) not in [1, 2, 3, 4, 5]:
                print("Erro: produto não cadastrado.")

            name = input("Insira o nome do produto: ")

            quantity = input("Insira a quantidade do produto: ")

            if int(quantity) <= 0:
                print("Erro: quantidade deve ser maior que zero")

            price = input("Insira o preço do produto: ")

            item = id, name, quantity, price

            list_items = insert_items(item)
            # Product(id, name, quantity, price)

            quantity_items_buy =- 1

        n += 1

    print("Finalizar atendimento")

    print_invoices(list_items)