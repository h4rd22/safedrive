# SafeDrive

Simula a parte de um carro que decide frear sozinho. O programa recebe a velocidade, três sensores de distância e a posição na faixa, e responde se está tudo bem, se é caso de atenção ou se o freio automático (AEB) deve entrar.

```
Distância validada: 39.50 m
Distância segura: 164.80 m
Status frontal: RISCO DE COLISÃO
AEB: ACIONADO
Margem lateral exigida: 0.80 m
Faixa esquerda: NORMAL
Faixa direita: ATENÇÃO
STATUS GERAL: INTERVENÇÃO CRÍTICA EXIGIDA
```

Nesse exemplo o carro está a 110 km/h em pista molhada, atrás de outro a 70 km/h. O radar leu 38 m, o lidar 39,5 m e a câmera 120 m.

## Rodar

```bash
python safedrive.py
python -m unittest -v
```

## Como ele decide

**Três sensores, uma distância.** Vale a leitura do meio (mediana). Se um sensor falha, como a câmera do exemplo, ele não puxa o resultado como puxaria em uma média.

**Distância segura.** É o que o carro anda até o motorista reagir mais o que anda freando: `v·t + v² / (2·atrito·9,81)`. O tempo de reação vai de 1 a 2 segundos, conforme a sensibilidade escolhida.

**Freio.** Com menos da metade da distância segura e se aproximando do carro da frente, o AEB é acionado.

**Faixa.** A margem lateral mínima é de 0,50 m até 80 km/h e cresce 1 cm a cada km/h acima disso.

É uma simulação para estudo. As fórmulas consideram pista reta e plana, e a distância segura não desconta o movimento do carro da frente.
