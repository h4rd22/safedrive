# Alexandre Davison

GRAVIDADE = 9.81


def converter_para_ms(velocidade):
    return velocidade / 3.6


def calcular_mediana(a, b, c):
    if (a >= b and a <= c) or (a <= b and a >= c):
        return a
    elif (b >= a and b <= c) or (b <= a and b >= c):
        return b
    else:
        return c


def tempo_de_reacao(modo):
    if modo == 1:
        return 1.0
    elif modo == 2:
        return 1.5
    else:
        return 2.0


def calcular_distancia_segura(velocidade, tempo, atrito):
    # distância percorrida até reagir + distância de frenagem
    v = converter_para_ms(velocidade)
    return (v * tempo) + (v * v) / (2 * atrito * GRAVIDADE)


def status_frontal(vel_atual, vel_frente, distancia_validada, distancia_segura):
    velocidade_relativa = vel_atual - vel_frente

    if velocidade_relativa <= 0:
        return "SEGURO"
    elif distancia_validada >= distancia_segura:
        return "SEGURO"
    elif distancia_validada >= distancia_segura * 0.5:
        return "ATENÇÃO"
    else:
        return "RISCO DE COLISÃO"


def status_aeb(frontal):
    if frontal == "RISCO DE COLISÃO":
        return "ACIONADO"
    else:
        return "não acionado"


def calcular_margem(velocidade):
    if velocidade <= 80:
        return 0.50
    else:
        return 0.50 + (velocidade - 80) * 0.01


def status_faixa(distancia, margem):
    if distancia < margem:
        return "PERIGO DE INVASÃO"
    elif distancia < margem + 0.20:
        return "ATENÇÃO"
    else:
        return "NORMAL"


def status_geral(frontal, esquerda, direita):
    if frontal == "RISCO DE COLISÃO" or esquerda == "PERIGO DE INVASÃO" or direita == "PERIGO DE INVASÃO":
        return "INTERVENÇÃO CRÍTICA EXIGIDA"
    elif frontal == "ATENÇÃO" or esquerda == "ATENÇÃO" or direita == "ATENÇÃO":
        return "ATENÇÃO"
    else:
        return "NORMAL"


def ler_numero(pergunta, minimo=0.0):
    while True:
        try:
            valor = float(input(pergunta).replace(",", "."))
        except ValueError:
            print("Digite um número")
            continue
        if valor >= minimo:
            return valor
        print(f"O valor mínimo é {minimo}")


def ler_modo():
    while True:
        modo = input("Nível de sensibilidade (1, 2 ou 3): ")
        if modo in ("1", "2", "3"):
            return int(modo)
        print("Escolha 1, 2 ou 3")


def main():
    vel_atual = ler_numero("Velocidade do veículo atual (km/h): ")
    vel_frente = ler_numero("Velocidade do veículo à frente (km/h): ")
    radar = ler_numero("Leitura do sensor radar (m): ")
    lidar = ler_numero("Leitura do sensor lidar (m): ")
    camera = ler_numero("Leitura do sensor câmera (m): ")
    atrito = ler_numero("Atrito da via (asfalto seco 0.8, molhado 0.4): ", minimo=0.05)
    modo = ler_modo()
    faixa_esquerda = ler_numero("Distância da faixa esquerda (m): ")
    faixa_direita = ler_numero("Distância da faixa direita (m): ")

    distancia_validada = calcular_mediana(radar, lidar, camera)
    tempo = tempo_de_reacao(modo)
    distancia_segura = calcular_distancia_segura(vel_atual, tempo, atrito)
    frontal = status_frontal(vel_atual, vel_frente, distancia_validada, distancia_segura)

    margem = calcular_margem(vel_atual)
    esquerda = status_faixa(faixa_esquerda, margem)
    direita = status_faixa(faixa_direita, margem)

    geral = status_geral(frontal, esquerda, direita)

    print(f"\nDistância validada: {distancia_validada:.2f} m")
    print(f"Distância segura: {distancia_segura:.2f} m")
    print(f"Status frontal: {frontal}")
    print(f"AEB: {status_aeb(frontal)}")
    print(f"Margem lateral exigida: {margem:.2f} m")
    print(f"Faixa esquerda: {esquerda}")
    print(f"Faixa direita: {direita}")
    print(f"STATUS GERAL: {geral}")


if __name__ == "__main__":
    main()
