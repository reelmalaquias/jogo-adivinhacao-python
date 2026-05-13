from random import randint
from time import sleep

NUMERO_MINIMO = 0
NUMERO_MAXIMO = 5


def mostrar_linha():
    print('-=-' * 14)


def ler_palpite():
    while True:
        try:
            palpite = int(input(f'\033[7;30;44mQual número eu pensei entre {NUMERO_MINIMO} e {NUMERO_MAXIMO}? \033[m'))

            if NUMERO_MINIMO <= palpite <= NUMERO_MAXIMO:
                return palpite
            else:
                print(f'\033[1;31mNúmero inválido! Digite um número entre {NUMERO_MINIMO} e {NUMERO_MAXIMO}.\033[m')

        except ValueError:
            print('\033[1;31mEntrada inválida! Digite apenas números inteiros.\033[m')


def perguntar_jogar_novamente():
    while True:
        resposta = input('\033[1;36mDeseja jogar novamente? [S/N]: \033[m').strip().upper()

        if resposta in ['S', 'N']:
            return resposta
        else:
            print('\033[1;31mOpção inválida! Digite apenas S para sim ou N para não.\033[m')


while True:
    numero_secreto = randint(NUMERO_MINIMO, NUMERO_MAXIMO)
    tentativas = 0

    mostrar_linha()
    print(f'\033[7;30;46mVou pensar em um número entre {NUMERO_MINIMO} e {NUMERO_MAXIMO}\033[m')
    mostrar_linha()

    while True:
        palpite = ler_palpite()
        tentativas += 1

        print('\033[1;7;31;40mPROCESSANDO...\033[m')
        sleep(1)

        if palpite == numero_secreto:
            print('\033[1;4;32mParabéns! Você acertou!\033[m')
            print(f'\033[1;32mVocê precisou de {tentativas} tentativa(s).\033[m')
            break
        elif palpite < numero_secreto:
            print('\033[1;33mVocê errou! O número secreto é maior.\033[m')
        else:
            print('\033[1;33mVocê errou! O número secreto é menor.\033[m')

    print('-' * 42)
    jogar_de_novo = perguntar_jogar_novamente()

    if jogar_de_novo == 'N':
        break

print('\n\033[1;34mObrigado por jogar! Até a próxima.\033[m')
input('Pressione ENTER para sair...')