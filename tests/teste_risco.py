import os
import sys

# Garante que o Python encontra a pasta 'src' independentemente de onde corres o comando
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.fetch_marine import calcular_risco


def correr_testes():
    cenarios = [
        (
            "Falha da API / Coordenadas em terra",
            {"wave_height": None, "swell_wave_period": 10.0},
            "SEM DADOS",
        ),
        (
            "Mar calmo de verão",
            {"wave_height": 0.4, "swell_wave_period": 6.0},
            "VERDE (Condições Moderadas)",
        ),
        (
            "Onda muito pequena com período longo (filtro de falso positivo)",
            {"wave_height": 0.3, "swell_wave_period": 14.0},
            "VERDE (Condições Moderadas)",
        ),
        (
            "Onda moderada-baixa mas com período longo (sobe para Amarelo)",
            {"wave_height": 0.5, "swell_wave_period": 12.0},
            "AMARELO (Atenção)",
        ),
        (
            "Ondulação significativa (Laranja por altura)",
            {"wave_height": 1.4, "swell_wave_period": 9.0},
            "LARANJA (Perigo / Correntes)",
        ),
        (
            "Onda média com swell forte (Laranja por período)",
            {"wave_height": 0.9, "swell_wave_period": 12.0},
            "LARANJA (Perigo / Correntes)",
        ),
        (
            "Tempestade / Energia severa (Vermelho)",
            {"wave_height": 1.6, "swell_wave_period": 14.0},
            "VERMELHO (Risco Alto)",
        ),
    ]

    for descricao, dados_simulados, esperado in cenarios:
        resultado = calcular_risco(dados_simulados)
        assert resultado == esperado, (
            f"FALHOU em '{descricao}': esperava '{esperado}', mas obteve '{resultado}'"
        )
        print(f"[PASS] {descricao} -> {resultado}")

    print("\nTodos os 7 testes de risco passaram com sucesso!")


if __name__ == "__main__":
    correr_testes()