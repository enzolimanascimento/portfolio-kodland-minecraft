# portfolio-kodland-minecraft
# Portfólio Minecraft + Programação

Olá! Sou o Enzo Lima, estudante de Engenharia de Software na UFC (Universidade Federal do Ceará). Jogo Minecraft há anos e gosto de usar o jogo como ponto de partida para aprender e ensinar programação. Aqui reúno alguns projetos com esse tema.

## Projetos

### 1. Gerenciador de Inventário do Minecraft (Python)

Arquivo: [`inventario_minecraft.py`](inventario_minecraft.py)

Um programa de terminal que funciona como o baú do Minecraft. A ideia veio de um sistema de controle de estoque que desenvolvi no projeto integrador do Senac: troquei os produtos por itens do jogo.

**O que ele faz:**
- Guarda e tira itens do baú
- Avisa quando algum item está abaixo do mínimo (hora de minerar mais!)
- Mostra o que dá para craftar com os itens disponíveis
- Crafta itens seguindo as receitas do jogo, como madeira → tábuas → gravetos → picareta

**Conceitos de programação usados:**
- Variáveis e dicionários (o inventário e as receitas)
- Laços `for` e `while` (percorrer os itens e manter o menu rodando)
- Condicionais `if` / `elif` / `else` (checar se dá para craftar)
- Funções (cada ação do menu é uma função)

**Como rodar:**
```
python inventario_minecraft.py
```

**Exemplo de uso:**
```
=== SEU BAÚ ===
- madeira: 10
- pedra: 6
- carvão: 3
- diamante: 1
Atenção: pouco(a) diamante! Tem 1, o ideal é 3.

Escolha: 4
O que você quer craftar? tábuas
Você craftou 4 tábuas!
```

**Por que usaria em aula:** o crafting é uma forma natural de explicar condicionais para crianças. "Se você tem 3 pedras e 2 gravetos, então pode fazer uma picareta" é exatamente o que o código faz.

## Contato

- GitHub: [enzolimanascimento](https://github.com/enzolimanascimento)
