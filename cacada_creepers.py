# Caça aos Creepers
# Feito por Enzo Lima, com PyGame Zero
#
# Creepers aparecem pela tela e começam a piscar antes de explodir.
# Clique neles antes que isso aconteça! Cada explosão tira um coração,
# e quanto mais pontos você faz, mais rápido eles chegam.
# Os creepers são desenhados com retângulos, então o jogo não precisa
# de nenhuma imagem extra.

import random
import pgzrun

WIDTH = 800
HEIGHT = 600
TITLE = "Caça aos Creepers"

TAMANHO = 64          # tamanho do creeper na tela
PIXEL = TAMANHO // 8  # o rosto do creeper é uma grade de 8x8, igual no jogo

creepers = []
explosoes = []
pontos = 0
vidas = 3
tempo_proximo = 1
fim_de_jogo = False


def reiniciar():
    global pontos, vidas, tempo_proximo, fim_de_jogo
    creepers.clear()
    explosoes.clear()
    pontos = 0
    vidas = 3
    tempo_proximo = 1
    fim_de_jogo = False


def novo_creeper():
    x = random.randint(20, WIDTH - TAMANHO - 20)
    y = random.randint(80, HEIGHT - TAMANHO - 20)
    # O pavio fica mais curto conforme a pontuação sobe, mas nunca menos que 1,2 s
    pavio = max(1.2, 3.0 - pontos * 0.05)
    creepers.append({"x": x, "y": y, "pavio": pavio})


def area_do_creeper(c):
    return Rect((c["x"], c["y"]), (TAMANHO, TAMANHO))


def pintar(x, y, coluna, linha, largura, altura, cor):
    # Pinta um "bloquinho" do rosto usando a grade de 8x8
    area = Rect((x + coluna * PIXEL, y + linha * PIXEL), (largura * PIXEL, altura * PIXEL))
    screen.draw.filled_rect(area, cor)


def desenhar_creeper(c):
    x, y = c["x"], c["y"]
    verde = (90, 180, 70)
    branco = (240, 240, 240)
    preto = (20, 20, 20)

    # No último segundo ele fica piscando, igual quando vai explodir no jogo
    cor = verde
    if c["pavio"] < 1 and int(c["pavio"] * 10) % 2 == 0:
        cor = branco

    screen.draw.filled_rect(area_do_creeper(c), cor)
    pintar(x, y, 1, 2, 2, 2, preto)  # olho esquerdo
    pintar(x, y, 5, 2, 2, 2, preto)  # olho direito
    pintar(x, y, 3, 4, 2, 1, preto)  # nariz
    pintar(x, y, 2, 5, 4, 2, preto)  # boca
    pintar(x, y, 2, 7, 1, 1, preto)  # canto da boca
    pintar(x, y, 5, 7, 1, 1, preto)  # outro canto


def draw():
    screen.fill((120, 190, 240))  # céu
    screen.draw.filled_rect(Rect((0, HEIGHT - 20), (WIDTH, 20)), (100, 160, 60))  # grama

    for c in creepers:
        desenhar_creeper(c)

    # A explosão é um círculo que cresce até sumir
    for e in explosoes:
        raio = int(70 * (1 - e["tempo"] / 0.4)) + 10
        screen.draw.filled_circle((e["x"], e["y"]), raio, (255, 150, 40))

    screen.draw.text(f"Pontos: {pontos}", (20, 20), fontsize=40, color="white")
    for i in range(vidas):
        screen.draw.filled_rect(Rect((WIDTH - 50 - i * 40, 25), (30, 30)), (220, 30, 30))

    if fim_de_jogo:
        screen.draw.text("FIM DE JOGO", center=(WIDTH // 2, HEIGHT // 2 - 40),
                         fontsize=80, color="white")
        screen.draw.text(f"Você derrotou {pontos} creepers!", center=(WIDTH // 2, HEIGHT // 2 + 20),
                         fontsize=40, color="white")
        screen.draw.text("Aperte ESPAÇO para jogar de novo", center=(WIDTH // 2, HEIGHT // 2 + 70),
                         fontsize=32, color="white")


def update(dt):
    global tempo_proximo, vidas, fim_de_jogo

    if fim_de_jogo:
        return

    # Contagem até o próximo creeper aparecer
    tempo_proximo -= dt
    if tempo_proximo <= 0:
        novo_creeper()
        tempo_proximo = max(0.4, 1.5 - pontos * 0.03)

    # Cada creeper vai queimando o pavio; se chegar a zero, explode
    for c in creepers[:]:
        c["pavio"] -= dt
        if c["pavio"] <= 0:
            creepers.remove(c)
            explosoes.append({"x": c["x"] + TAMANHO // 2, "y": c["y"] + TAMANHO // 2, "tempo": 0.4})
            vidas -= 1
            if vidas <= 0:
                fim_de_jogo = True

    for e in explosoes[:]:
        e["tempo"] -= dt
        if e["tempo"] <= 0:
            explosoes.remove(e)


def on_mouse_down(pos):
    global pontos
    if fim_de_jogo:
        return
    # Começa pelo último desenhado, que é o que está "por cima" na tela
    for c in reversed(creepers):
        if area_do_creeper(c).collidepoint(pos):
            creepers.remove(c)
            pontos += 1
            break


def on_key_down(key):
    if fim_de_jogo and key == keys.SPACE:
        reiniciar()


pgzrun.go()
