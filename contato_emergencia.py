from __future__ import annotations
from datetime import date
from contato import Contato


class ContatoEmergencia(Contato):
    def __init__(self, nome: str, telefone: str, datanasc: date, email: str, prioridade: bool = True) -> None:
        super().__init__(nome, telefone, datanasc, email)
        self._prioridade = prioridade

    @property
    def prioridade(self) -> bool:
        return self._prioridade