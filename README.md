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

### 2. Caça aos Creepers (PyGame Zero)

Arquivo: [`cacada_creepers.py`](cacada_creepers.py)

Um jogo de reflexo: creepers aparecem pela tela e começam a piscar antes de explodir. O jogador precisa clicar neles a tempo. Cada explosão tira um coração, e quanto mais pontos, mais rápido os creepers chegam.

**Como funciona:**
- Os creepers surgem em posições aleatórias, cada um com um "pavio" que vai diminuindo
- No último segundo eles piscam em branco, como no jogo
- Clicar no creeper vale 1 ponto; deixar explodir custa 1 coração
- Com 3 explosões, é fim de jogo (ESPAÇO reinicia)
- O rosto do creeper é desenhado com código, numa grade de 8x8, sem usar imagens

**Conceitos de programação usados:**
- Listas e dicionários (cada creeper guarda posição e tempo de pavio)
- Laços `for` (atualizar e desenhar todos os creepers)
- Condicionais (detectar clique, explosão e fim de jogo)
- Eventos do PyGame Zero (`draw`, `update`, `on_mouse_down`, `on_key_down`)
- Números aleatórios com `random`

**Como rodar:**
```
pip install pgzero
python cacada_creepers.py
```

**Por que usaria em aula:** é um jogo que as crianças entendem na hora e que dá para ir melhorando junto com elas, por exemplo adicionando um som de explosão, um recorde ou um creeper carregado que vale mais pontos.

### 3. Jogo de clique do Creeper (Scratch)

Link: [Jogar no Scratch](https://scratch.mit.edu/projects/1438702942)

Minha primeira versão do jogo do Creeper, feita no Scratch. O jogador clica no creeper para ganhar pontos. Foi a partir dela que criei a versão em PyGame Zero.

**Conceitos usados:** eventos ("quando este ator for clicado"), variáveis (pontuação) e repetição.

**Por que usaria em aula:** o Scratch é ótimo para crianças menores começarem, porque mostra a mesma lógica dos códigos em Python usando blocos. Comparar as duas versões do jogo ajuda a entender que a ideia é a mesma, só muda a forma de escrever.

## Contato

- GitHub: [enzolimanascimento](https://github.com/enzolimanascimento)
