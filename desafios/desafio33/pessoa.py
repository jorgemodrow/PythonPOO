from abc import ABC
from datetime import date

class Pessoa(ABC):
    def __init__(self, nome, nascimento):
        self._nome = nome
        self._nascimento = nascimento

    @property
    def nascimento(self):
        return self._nascimento

    @nascimento.setter
    def nascimento(self, ano):
        if 1920 <= ano <= date.today().year:
            self._nascimento = ano
        else:
            raise ValueError(f'Ano {ano} é inválido')

    @property
    def idade(self):
        return date.today().year - self._nascimento

    @idade.setter
    def idade(self, valor):
        raise PermissionError('Você não pode alterar a idade. Mude o ano de nascimento.')


class Aluno(Pessoa):
    def __init__(self, nome, anonasc, curso):
        super().__init__(nome, anonasc)
        self.cursos_oficiais = ['ADM', 'ADS', 'ENG', 'CONT']
        self.curso = curso

    @property
    def curso(self):
        return self._curso

    @curso.setter
    def curso(self, valor):
        if valor in self.cursos_oficiais:
            self._curso = valor
        else:
            raise ValueError(f'ERRO! O curso {valor} não está na lista.')

    def add_curso(self, curso):
        curso = curso.strip().upper()
        if curso in self.cursos_oficiais:
            print(f'ERRO! {curso} já está na lista.')
        elif len(curso) > 5:
            print(f'ERRO! O nome do curso deve ter no máximo 5 caracteres.')
        elif len(curso) < 3:
            print(f'ERRO! O nome do curso deve ter no mínimo 3 caracteres.')
        else:
            self.cursos_oficiais.append(curso)