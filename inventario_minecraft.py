# Gerenciador de Inventário do Minecraft
# Feito por Enzo Lima
#
# A ideia surgiu de um sistema de estoque que fiz no Senac: aqui o "estoque"
# virou o baú do Minecraft. Dá pra guardar e tirar itens, receber um aviso
# quando algo está acabando e descobrir o que dá pra craftar.

# O que tem no baú quando o programa começa
inventario = {
    "madeira": 10,
    "pedra": 6,
    "carvão": 3,
    "diamante": 1,
}

# Abaixo dessas quantidades, o programa avisa que é hora de minerar mais
estoque_minimo = {
    "madeira": 5,
    "pedra": 3,
    "carvão": 2,
    "diamante": 3,
}

# Cada receita diz o que ela gasta e quantos itens ela gera
# (por exemplo, 1 madeira vira 4 tábuas, igual no jogo)
receitas = {
    "tábuas": ({"madeira": 1}, 4),
    "graveto": ({"tábuas": 2}, 4),
    "mesa de trabalho": ({"tábuas": 4}, 1),
    "tocha": ({"carvão": 1, "graveto": 1}, 4),
    "picareta de pedra": ({"pedra": 3, "graveto": 2}, 1),
    "picareta de diamante": ({"diamante": 3, "graveto": 2}, 1),
}


def mostrar_inventario():
    print("\n=== SEU BAÚ ===")
    if not inventario:
        print("O baú está vazio!")
    for item, quantidade in inventario.items():
        print(f"- {item}: {quantidade}")


def verificar_alertas():
    # Passa por cada item e confere se ainda tem o suficiente
    for item, minimo in estoque_minimo.items():
        if inventario.get(item, 0) < minimo:
            print(f"Atenção: pouco(a) {item}! Tem {inventario.get(item, 0)}, o ideal é {minimo}.")


def adicionar_item():
    item = input("Qual item você coletou? ").strip().lower()
    quantidade = int(input("Quantos? "))
    # Se o item ainda não existe no baú, começa do zero
    inventario[item] = inventario.get(item, 0) + quantidade
    print(f"{quantidade} {item} guardado(s) no baú!")


def remover_item():
    item = input("Qual item você vai tirar? ").strip().lower()
    quantidade = int(input("Quantos? "))
    if inventario.get(item, 0) >= quantidade:
        inventario[item] -= quantidade
        # Se acabou, tira o item da lista pra não ficar "madeira: 0"
        if inventario[item] == 0:
            del inventario[item]
        print(f"Você tirou {quantidade} {item} do baú.")
    else:
        print(f"Você não tem {item} suficiente.")


def pode_craftar(ingredientes):
    # Basta faltar um ingrediente pra receita não funcionar
    for item, quantidade in ingredientes.items():
        if inventario.get(item, 0) < quantidade:
            return False
    return True


def mostrar_craftaveis():
    print("\n=== O QUE DÁ PARA CRAFTAR ===")
    encontrou = False
    for nome, (ingredientes, _) in receitas.items():
        if pode_craftar(ingredientes):
            print(f"- {nome}")
            encontrou = True
    if not encontrou:
        print("Nada por enquanto. Vá minerar mais!")


def craftar():
    nome = input("O que você quer craftar? ").strip().lower()
    if nome not in receitas:
        print("Essa receita não existe.")
        return
    ingredientes, produz = receitas[nome]
    if not pode_craftar(ingredientes):
        print("Faltam ingredientes.")
        return
    # Primeiro gasta os ingredientes, depois coloca o item novo no baú
    for item, quantidade in ingredientes.items():
        inventario[item] -= quantidade
        if inventario[item] == 0:
            del inventario[item]
    inventario[nome] = inventario.get(nome, 0) + produz
    print(f"Você craftou {produz} {nome}!")


def menu():
    # O programa fica rodando até o jogador escolher sair
    while True:
        mostrar_inventario()
        verificar_alertas()
        print("\n1 - Guardar item")
        print("2 - Tirar item")
        print("3 - Ver o que dá para craftar")
        print("4 - Craftar")
        print("0 - Sair")
        opcao = input("Escolha: ").strip()

        if opcao == "1":
            adicionar_item()
        elif opcao == "2":
            remover_item()
        elif opcao == "3":
            mostrar_craftaveis()
        elif opcao == "4":
            craftar()
        elif opcao == "0":
            print("Até a próxima aventura!")
            break
        else:
            print("Opção inválida.")


menu()
