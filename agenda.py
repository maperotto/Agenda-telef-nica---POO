from __future__ import annotations
from contato import Contato
from evento import Evento


class Agenda:
    __contatos: list[Contato] = []
    __eventos: list[Evento] = []

    def __init__(self, item: Contato | Evento | None = None) -> None:
        if isinstance(item, Contato):
            Agenda.__contatos.append(item)
        elif isinstance(item, Evento):
            Agenda.__eventos.append(item)

    @staticmethod
    def contatos() -> list[Contato]:
        return Agenda.__contatos

    @staticmethod
    def eventos() -> list[Evento]:
        return Agenda.__eventos