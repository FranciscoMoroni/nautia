import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.fetch_marine import calcular_risco


def correr_testes():
    cenarios = [
        (
            "Falha da API / Coordenadas em terra",
            {"wave_height": None, "swell_wave_period": 10.0},
            "SEM_DADOS",
        ),
        (
            "Mar calmo de verão",
            {"wave_height": 0.4, "swell_wave_period": 6.0},
            "VERDE",
        ),
        (
            "Onda muito pequena com período longo (filtro de falso positivo)",
            {"wave_height": 0.3, "swell_wave_period": 14.0},
            "VERDE",
        ),
        (
            "Onda moderada-baixa com período longo (sobe para Amarelo)",
            {"wave_height": 0.5, "swell_wave_period": 12.0},
            "AMARELO",
        ),
        (
            "Ondulação moderada-alta (Amarelo por altura)",
            {"wave_height": 1.0, "swell_wave_period": 9.0},
            "AMARELO",
        ),
        (
            "Ondulação forte / swell energético (Vermelho)",
            {"wave_height": 1.6, "swell_wave_period": 13.0},
            "VERMELHO",
        ),
    ]

    for descricao, dados_simulados, esperado in cenarios:
        resultado = calcular_risco(dados_simulados)
        assert resultado["nivel"] == esperado, (
            f"FALHOU em '{descricao}': esperava '{esperado}', mas obteve '{resultado['nivel']}'"
        )
        print(f"[PASS] {descricao} -> {resultado['nivel']} {resultado['rgb']}")

    print("\nTodos os 6 testes de risco passaram com sucesso!")


if __name__ == "__main__":
    correr_testes()