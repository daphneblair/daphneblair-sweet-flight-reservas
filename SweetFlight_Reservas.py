# Sistema de Reservas de Passagens - Sweet Flight
# Aluna: Dhenyffer Gabriele
# Linguagem: Python 3

# =============================================================================
# Algoritmo  : Gestão de Reservas de Passagens - Sweet Flight
# Linguagem  : Python 3
# Disciplina : Algoritmos e Programação
# Aluna      : Dhenyffer Gabriele
# Data       : 30/05/2026
# Versão     : 2.1
# =============================================================================


class Reserva:
    def __init__(self, num_aviao: int, nome_passageiro: str):
        self.num_aviao = num_aviao
        self.nome_passageiro = nome_passageiro

    def exibir(self, indice: int):
        print(f"  Reserva n. {indice}")
        print(f"    Passageiro : {self.nome_passageiro}")
        print(f"    Avião      : {self.num_aviao}")
        print("  ----------------------------------")


def exibir_cabecalho():
    print("=" * 54)
    print("        BEM-VINDO AO SISTEMA DE RESERVAS")
    print("                 SWEET FLIGHT")
    print("=" * 54)
    print()


def exibir_menu():
    print()
    print("=" * 54)
    print("                MENU PRINCIPAL")
    print("=" * 54)
    print("  1 - Consultar aviões cadastrados")
    print("  2 - Realizar nova reserva")
    print("  3 - Consultar todas as reservas")
    print("  4 - Verificar disponibilidade de assentos")
    print("  5 - Encerrar o sistema")
    print("=" * 54)


def exibir_avioes_cadastrados(avioes: list, assentos: list, qtd_avioes: int):
    print()
    print("-" * 54)
    print("          AVIÕES CADASTRADOS NO SISTEMA")
    print("-" * 54)
    print(f"  Total de aviões cadastrados: {qtd_avioes}")
    print()
    print(f"  {'Nº':<6} {'Número do Avião':<20} {'Assentos Disponíveis'}")
    print("  " + "-" * 48)

    for i in range(qtd_avioes):
        status = f"{assentos[i]} assento(s)" if assentos[i] > 0 else "ESGOTADO"
        print(f"  {i + 1:<6} {avioes[i]:<20} {status}")

    print("  " + "-" * 48)


def cadastrar_avioes() -> tuple:
    while True:
        try:
            qtd_avioes = int(input("Informe a quantidade de aviões a cadastrar (1 a 4): "))
            if 1 <= qtd_avioes <= 4:
                break
            else:
                print("Valor inválido! Por favor, informe um número entre 1 e 4.")
        except ValueError:
            print("Entrada inválida! Digite apenas números inteiros.")

    avioes = [None] * 4
    assentos = [None] * 4

    print()
    print("-" * 54)
    print("             CADASTRO DOS AVIÕES")
    print("-" * 54)

    for i in range(qtd_avioes):
        print()
        print(f"  --- Avião {i + 1} de {qtd_avioes} ---")

        while True:
            try:
                avioes[i] = int(input(f"  Número identificador do avião {i + 1}: "))
                break
            except ValueError:
                print("  Entrada inválida! Digite apenas números inteiros.")

        while True:
            try:
                assentos[i] = int(
                    input(f"  Quantidade de assentos disponíveis no avião {avioes[i]}: ")
                )
                if assentos[i] > 0:
                    break
                else:
                    print("  A quantidade de assentos deve ser maior que zero.")
            except ValueError:
                print("  Entrada inválida! Digite apenas números inteiros.")

        print(f"  ✔ Avião {avioes[i]} cadastrado com {assentos[i]} assento(s).")

    print()
    print("Cadastro concluído com sucesso!")
    exibir_avioes_cadastrados(avioes, assentos, qtd_avioes)

    return avioes, assentos, qtd_avioes


def realizar_reserva(avioes: list, assentos: list, qtd_avioes: int,
                     reservas: list) -> list:
    print()
    print("-" * 54)
    print("              REALIZAR NOVA RESERVA")
    print("-" * 54)

    if len(reservas) >= 200:
        print("Limite máximo de reservas atingido (200).")
        return reservas

    print("Aviões disponíveis para reserva:")
    print()
    print(f"  {'Número do Avião':<20} {'Assentos Disponíveis'}")
    print("  " + "-" * 40)
    for i in range(qtd_avioes):
        if assentos[i] > 0:
            print(f"  {avioes[i]:<20} {assentos[i]} assento(s)")
        else:
            print(f"  {avioes[i]:<20} ESGOTADO")
    print("  " + "-" * 40)

    print()
    while True:
        try:
            aviao_escolhido = int(input("Informe o número do avião desejado: "))
            break
        except ValueError:
            print("Entrada inválida! Digite apenas números inteiros.")

    encontrado = False

    for i in range(qtd_avioes):
        if avioes[i] == aviao_escolhido:
            encontrado = True

            if assentos[i] > 0:
                nome_passageiro = input("Informe o nome completo do passageiro: ").strip()

                nova_reserva = Reserva(aviao_escolhido, nome_passageiro)
                reservas.append(nova_reserva)

                assentos[i] -= 1

                print()
                print("  Reserva realizada com sucesso!")
                print("  --------------------------------")
                print(f"  N. da reserva    : {len(reservas)}")
                print(f"  Passageiro       : {nova_reserva.nome_passageiro}")
                print(f"  Avião            : {nova_reserva.num_aviao}")
                print(f"  Assentos restant.: {assentos[i]}")
                print("  --------------------------------")

            else:
                print()
                print(f"Não há assentos disponíveis para o avião {aviao_escolhido}.")

            break

    if not encontrado:
        print()
        print(f"Avião número {aviao_escolhido} não foi encontrado no sistema.")

    return reservas


def consultar_reservas(reservas: list):
    print()
    print("-" * 54)
    print("         CONSULTA DE RESERVAS REALIZADAS")
    print("-" * 54)

    if len(reservas) == 0:
        print("Nenhuma reserva foi realizada até o momento.")
    else:
        print(f"Total de reservas realizadas: {len(reservas)}")
        print()
        for i, reserva in enumerate(reservas, start=1):
            reserva.exibir(i)


def verificar_disponibilidade(avioes: list, assentos: list, qtd_avioes: int):
    print()
    print("-" * 54)
    print("          DISPONIBILIDADE DE ASSENTOS")
    print("-" * 54)
    print(f"  {'Número do Avião':<20} {'Status'}")
    print("  " + "-" * 40)

    for i in range(qtd_avioes):
        if assentos[i] > 0:
            print(f"  {avioes[i]:<20} {assentos[i]} assento(s) disponível(is)")
        else:
            print(f"  {avioes[i]:<20} ESGOTADO")

    print("  " + "-" * 40)


def main():
    exibir_cabecalho()

    avioes, assentos, qtd_avioes = cadastrar_avioes()

    reservas = []

    continuar = True

    while continuar:
        exibir_menu()

        try:
            opcao = int(input("  Escolha uma opção: "))
        except ValueError:
            opcao = -1

        if opcao == 1:
            exibir_avioes_cadastrados(avioes, assentos, qtd_avioes)

        elif opcao == 2:
            reservas = realizar_reserva(avioes, assentos, qtd_avioes, reservas)

        elif opcao == 3:
            consultar_reservas(reservas)

        elif opcao == 4:
            verificar_disponibilidade(avioes, assentos, qtd_avioes)

        elif opcao == 5:
            continuar = False
            print()
            print("=" * 54)
            print("  Obrigado por utilizar o Sistema de Reservas")
            print("  Sweet Flight. Até a próxima!")
            print("=" * 54)

        else:
            print()
            print("Opção inválida! Selecione uma opção entre 1 e 5.")


if __name__ == "__main__":
    main()

