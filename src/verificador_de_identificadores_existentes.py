class ResumoDeIdentificadores:
    """Resultado da comparação entre os identificadores buscados e os que já existem na tabela."""

    def __init__(self, identificadores_informados, identificadores_existentes):
        self.identificadores_informados = identificadores_informados
        self.identificadores_existentes = identificadores_existentes
        self.identificadores_novos = self.calcular_identificadores_novos()

    def calcular_identificadores_novos(self):
        identificadores_novos = []

        for identificador in self.identificadores_informados:
            if identificador not in self.identificadores_existentes:
                identificadores_novos.append(identificador)

        return identificadores_novos

    @property
    def total_existente(self):
        total = 0

        for identificador in self.identificadores_informados:
            if identificador in self.identificadores_existentes:
                total += 1

        return total

    @property
    def total_novo(self):
        return len(self.identificadores_novos)

    def texto_resumo(self):
        return f"Já existentes: {self.total_existente}, novos: {self.total_novo}"


class VerificadorDeIdentificadoresExistentes:
    """Busca, numa tabela, quais identificadores já estão cadastrados antes do processamento dos dados."""

    def __init__(self, banco, nome_schema, nome_tabela, nome_coluna_identificador):
        self.banco = banco
        self.nome_schema = nome_schema
        self.nome_tabela = nome_tabela
        self.nome_coluna_identificador = nome_coluna_identificador

    def buscar_todos_identificadores_existentes(self):
        consulta = f"SELECT {self.nome_coluna_identificador} FROM {self.nome_schema}.{self.nome_tabela}"

        linhas_encontradas = self.banco.executar_consulta(consulta)

        identificadores_existentes = set()
        for linha in linhas_encontradas:
            identificadores_existentes.add(linha[0])

        return identificadores_existentes

    def verificar(self, identificadores_informados, identificadores_existentes):
        return ResumoDeIdentificadores(identificadores_informados, identificadores_existentes)
