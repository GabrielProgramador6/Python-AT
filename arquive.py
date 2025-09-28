from model.Product import Product

ARQ = "produtos.csv"

def read_csv():
    product = []

    try:
        with open(ARQ, encoding="utf-8", mode="r") as arq:
            for line in arq:
                field = line.split(",")
                id, name, quantity, price = field[0], field[1], field[2], field[3]
                product.append(Product(id, name, quantity, price))
    except Exception as ex:
        print(ex)

    return product