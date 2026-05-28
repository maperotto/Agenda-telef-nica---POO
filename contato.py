from __future__ import annotations
from datetime import date


class Contato:
    __slots__ = ("_nome", "_telefone", "_datanasc", "_email")

    def __init__(self, nome: str, telefone: str, datanasc: date, email: str) -> None:
        self.nome = nome
        self.telefone = telefone
        self.datanasc = datanasc
        self.email = email

    @property
    def nome(self) -> str:
        return self._nome

    @nome.setter
    def nome(self, valor: str) -> None:
        self._nome = valor

    @property
    def telefone(self) -> str:
        return self._telefone

    @telefone.setter
    def telefone(self, valor: str) -> None:
        self._telefone = valor

    @property
    def datanasc(self) -> date:
        return self._datanasc

    @datanasc.setter
    def datanasc(self, valor: date) -> None:
        self._datanasc = valor

    @property
    def email(self) -> str:
        return self._email

    @email.setter
    def email(self, valor: str) -> None:
        self._email = valor

    def __str__(self) -> str:
        data_formatada = self._datanasc.strftime("%d/%m/%Y")
        return f"{self._nome}\n{self._telefone}\n{data_formatada}\n{self._email}"