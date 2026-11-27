"""Protótipo do algoritmo de classificação do CMA (Frente 2, Opção B).

Lê os equipamentos simulados, aplica as regras de decisão e mostra a lista
ordenada: crítica primeiro, depois atenção, depois normal.
Os limites são valores de referência definidos pela equipe (dados simulados).
"""
import csv
from pathlib import Path

# Limites da variável principal de cada tipo: (atenção, crítica)
LIMITES_VAR_PRINCIPAL = {
    "CFTV": (2.0, 10.0),     # perda de pacotes de vídeo (%)
    "PMV": (1.0, 5.0),       # pixels com falha (%)
    "SAT": (5.0, 20.0),      # leituras inválidas no dia (%)
    "SCA": (1, 3),           # sensores da estação com falha (quantidade)
    "CALLBOX": (1, 2),       # testes de chamada com falha (últimos 3)
}

# Performance mínima do sistema (%) — PER Fernão Dias, Tabela 1.
# O Callbox não está no PER federal: a equipe adotou 97%.
DISPONIBILIDADE_MINIMA = {"CFTV": 99.0, "PMV": 97.0, "SAT": 97.0, "SCA": 97.0, "CALLBOX": 97.0}

TEMP_ATENCAO = 55     # °C
TEMP_CRITICA = 65     # °C
MAX_SEM_COMUNICACAO = 15   # minutos
NIVEL = {"NORMAL": 0, "ATENÇÃO": 1, "CRÍTICA": 2}


def regras_criticas(eq):
    """Devolve a lista de regras críticas que o equipamento disparou."""
    motivos = []
    if eq["minutos_sem_comunicacao"] > MAX_SEM_COMUNICACAO:
        motivos.append("C1 sem comunicação")
    _, lim_critico = LIMITES_VAR_PRINCIPAL[eq["tipo"]]
    if eq["var_principal"] >= lim_critico:
        motivos.append("C2 variável principal crítica")
    if eq["temp_interna_c"] >= TEMP_CRITICA:
        motivos.append("C3 temperatura crítica")
    return motivos


def regras_atencao(eq):
    """Devolve a lista de regras de atenção que o equipamento disparou."""
    motivos = []
    lim_atencao, lim_critico = LIMITES_VAR_PRINCIPAL[eq["tipo"]]
    if not eq["leituras_validas"]:
        motivos.append("A1 leitura inválida")
    if lim_atencao <= eq["var_principal"] < lim_critico:
        motivos.append("A2 variável principal em atenção")
    if TEMP_ATENCAO <= eq["temp_interna_c"] < TEMP_CRITICA:
        motivos.append("A3 temperatura elevada")
    if eq["reinicios_24h"] >= 3:
        motivos.append("A4 reinicializações")
    if eq["alarme_repetido_7d"] >= 3:
        motivos.append("A5 alarme repetido")
    if eq["disponibilidade_30d"] < DISPONIBILIDADE_MINIMA[eq["tipo"]]:
        motivos.append("A6 disponibilidade abaixo do mínimo")
    return motivos


def classificar(eq):
    """Verifica do mais grave para o menos grave e guarda todos os motivos."""
    criticas = regras_criticas(eq)
    atencao = regras_atencao(eq)
    if criticas:
        classe = "CRÍTICA"
    elif atencao:
        classe = "ATENÇÃO"
    else:
        classe = "NORMAL"
    return classe, criticas + atencao


def carregar(caminho):
    numeros = ["km", "minutos_sem_comunicacao", "var_principal", "temp_interna_c",
               "reinicios_24h", "alarme_repetido_7d", "disponibilidade_30d"]
    equipamentos = []
    with open(caminho, encoding="utf-8") as f:
        for linha in csv.DictReader(f):
            for campo in numeros:
                linha[campo] = float(linha[campo])
            linha["leituras_validas"] = linha["leituras_validas"] == "sim"
            equipamentos.append(linha)
    return equipamentos


def main():
    arquivo = Path(__file__).parent.parent / "dados" / "equipamentos_simulados.csv"
    equipamentos = carregar(arquivo)
    por_id = {eq["id_ativo"]: eq for eq in equipamentos}   # busca direta por ID

    for eq in equipamentos:                               # repetição: percorre todos
        eq["classe"], eq["motivos"] = classificar(eq)

    peso_criticidade = {"Alta": 2, "Media": 1, "Baixa": 0}
    fila = sorted(equipamentos,
                  key=lambda e: (NIVEL[e["classe"]], peso_criticidade[e["criticidade"]]),
                  reverse=True)

    print(f"{'ID':<11}{'Classe':<9}{'Criticidade':<12}Regras disparadas")
    for eq in fila:
        print(f"{eq['id_ativo']:<11}{eq['classe']:<9}{eq['criticidade']:<12}"
              f"{', '.join(eq['motivos']) or '—'}")
    print("\nBusca por ID (PMV-078N):", por_id["PMV-078N"]["classe"])


if __name__ == "__main__":
    main()
