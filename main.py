from __future__ import annotations
from datetime import date
from contato import Contato
from contato_emergencia import ContatoEmergencia
from evento import Evento
from agenda import Agenda


def ler_data(texto: str) -> date | None:
    partes = texto.strip().split("/")
    if len(partes) != 3:
        return None
    try:
        dia = int(partes[0])
        mes = int(partes[1])
        ano = int(partes[2])
        return date(ano, mes, dia)
    except ValueError:
        return None


def criar_contato() -> None:
    nome = input("Nome: ").strip()
    telefone = input("Telefone: ").strip()
    data_texto = input("Data de nascimento (dd/mm/aaaa): ").strip()
    datanasc = ler_data(data_texto)
    if datanasc is None:
        print("Data invalida")
        return
    email = input("E-mail: ").strip()
    contato = Contato(nome, telefone, datanasc, email)
    Agenda(contato)
    print("Contato criado")


def editar_contato() -> None:
    contatos = Agenda.contatos()
    if not contatos:
        print("Nao ha contatos")
        return
    listar_contatos()
    escolha = input("Escolha o numero do contato: ").strip()
    try:
        indice = int(escolha) - 1
    except ValueError:
        print("Opcao invalida")
        return
    if indice < 0 or indice >= len(contatos):
        print("Opcao invalida")
        return
    contato = contatos[indice]
    nome = input("Novo nome (enter para manter): ").strip()
    if nome:
        contato.nome = nome
    telefone = input("Novo telefone (enter para manter): ").strip()
    if telefone:
        contato.telefone = telefone
    data_texto = input("Nova data de nascimento (dd/mm/aaaa, enter para manter): ").strip()
    if data_texto:
        datanasc = ler_data(data_texto)
        if datanasc is None:
            print("Data invalida")
            return
        contato.datanasc = datanasc
    email = input("Novo e-mail (enter para manter): ").strip()
    if email:
        contato.email = email
    print("Contato atualizado")


def listar_contatos() -> None:
    contatos = Agenda.contatos()
    if not contatos:
        print("Nao ha contatos")
        return
    for i, contato in enumerate(contatos, start=1):
        print(f"[{i}]\n{contato}")


def criar_contato_emergencia() -> None:
    nome = input("Nome: ").strip()
    telefone = input("Telefone: ").strip()
    data_texto = input("Data de nascimento (dd/mm/aaaa): ").strip()
    datanasc = ler_data(data_texto)
    if datanasc is None:
        print("Data invalida")
        return
    email = input("E-mail: ").strip()
    contato = ContatoEmergencia(nome, telefone, datanasc, email)
    Agenda(contato)
    print("Contato de emergencia criado")


def criar_evento() -> None:
    contatos = Agenda.contatos()
    if not contatos:
        print("Nao ha contatos para associar")
        return
    descricao = input("Descricao: ").strip()
    data_inicio_texto = input("Data inicio (dd/mm/aaaa): ").strip()
    data_fim_texto = input("Data fim (dd/mm/aaaa): ").strip()
    data_inicio = ler_data(data_inicio_texto)
    data_fim = ler_data(data_fim_texto)
    if data_inicio is None or data_fim is None:
        print("Data invalida")
        return
    listar_contatos()
    escolha = input("Escolha o numero do contato: ").strip()
    try:
        indice = int(escolha) - 1
    except ValueError:
        print("Opcao invalida")
        return
    if indice < 0 or indice >= len(contatos):
        print("Opcao invalida")
        return
    contato = contatos[indice]
    evento = Evento(descricao, data_inicio, data_fim, contato)
    Agenda(evento)
    print("Evento criado")


def listar_eventos() -> None:
    eventos = Agenda.eventos()
    if not eventos:
        print("Nao ha eventos")
        return
    for i, evento in enumerate(eventos, start=1):
        print(f"[{i}]\n{evento.get_informacoes()}")


def menu() -> None:
    while True:
        print("\n1 - Criar contato")
        print("2 - Editar contato")
        print("3 - Listar contatos")
        print("4 - Criar contato de emergencia")
        print("5 - Criar evento")
        print("6 - Listar eventos")
        print("0 - Sair")
        opcao = input("Opcao: ").strip()
        match opcao:
            case "1":
                criar_contato()
            case "2":
                editar_contato()
            case "3":
                listar_contatos()
            case "4":
                criar_contato_emergencia()
            case "5":
                criar_evento()
            case "6":
                listar_eventos()
            case "0":
                total = Evento.get_total_eventos()
                print(f"Total de eventos: {total}")
                break
            case _:
                print("Opcao invalida")


if __name__ == "__main__":
    menu()