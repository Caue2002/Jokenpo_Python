import random


def valida_int(pergunta, minimo, maximo):
    while True:
        try:
            valor = int(input(pergunta))
            if minimo <= valor <= maximo:
                return valor
            else:
                print(f'Escolha um valor entre {minimo} e {maximo}.')
        except ValueError:
            print('Entrada inválida. Digite um número inteiro.')


def vencedor(jogador1, jogador2, placar):
    if jogador1 == jogador2:
        placar['empate'] += 1
    elif (
        (jogador1 == 1 and jogador2 == 3) or
        (jogador1 == 2 and jogador2 == 1) or
        (jogador1 == 3 and jogador2 == 2)
    ):
        placar['jogador1'] += 1
    else:
        placar['jogador2'] += 1


def nome_jogada(valor):
    if valor == 1:
        return 'Pedra'
    elif valor == 2:
        return 'Papel'
    elif valor == 3:
        return 'Tesoura'


def main():
    print('JOKENPO')
    print('1 - Pedra')
    print('2 - Papel')
    print('3 - Tesoura')
    print('0 - Sair\n')

    jogadas = []
    placar = {
        'jogador1': 0,
        'jogador2': 0,
        'empate': 0
    }

    while True:
        j1 = valida_int('Escolha a sua jogada: ', 0, 3)

        if j1 == 0:
            break

        j2 = random.randint(1, 3)
        jogadas.append((j1, j2))
        vencedor(j1, j2, placar)

        print(f'Você jogou: {nome_jogada(j1)}')
        print(f'Computador jogou: {nome_jogada(j2)}\n')

    print('\nHistórico de jogadas:')
    for j1, j2 in jogadas:
        print(f'Jogador: {nome_jogada(j1)} | Computador: {nome_jogada(j2)}')

    print('\nResultado final:')
    print(f'Vitórias do Jogador: {placar["jogador1"]}')
    print(f'Vitórias do Computador: {placar["jogador2"]}')
    print(f'Empates: {placar["empate"]}')


if __name__ == "__main__":
    main()
