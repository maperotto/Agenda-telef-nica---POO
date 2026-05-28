from __future__ import annotations
from datetime import date
from contato import Contato


class Evento:
    __total_eventos = 0

    def __init__(self, descricao: str, data_inicio: date, data_fim: date, contato: Contato) -> None:
        self._descricao = descricao
        self._data_inicio = data_inicio
        self._data_fim = data_fim
        self._contato = contato
        Evento.__total_eventos += 1

    def get_informacoes(self) -> str:
        di = self._data_inicio.strftime("%d/%m/%Y")
        df = self._data_fim.strftime("%d/%m/%Y")
        return f"{self._descricao}\n{di}\n{df}\n{self._contato.nome}"

    @staticmethod
    def get_total_eventos() -> int:
        return Evento.__total_eventos