from datetime import datetime
import json
import os
import requests

PRAIAS = {
    "ursa": {
        "nome": "Praia da Ursa (Sintra)",
        "lat": 38.7905,
        "lon": -9.4945,
    },
    "costa_nova": {
        "nome": "Praia da Costa Nova (Ílhavo)",
        "lat": 40.6195,
        "lon": -8.7565,
    },
    "prainha": {
        "nome": "Praia da Prainha (Algarve)",
        "lat": 37.1180,
        "lon": -8.5875,
    },
    "porto_dinheiro": {
        "nome": "Praia de Porto Dinheiro (Lourinhã)",
        "lat": 39.2185,
        "lon": -9.3420,
    },
}


def obter_dados_mar(lat, lon):
    url = "https://marine-api.open-meteo.com/v1/marine"
    params = {
        "latitude": lat,
        "longitude": lon,
        "current": "wave_height,wave_direction,wave_period,swell_wave_height,swell_wave_period",
        "timezone": "Europe/Lisbon",
    }
    resposta = requests.get(url, params=params, timeout=10)
    resposta.raise_for_status()
    return resposta.json().get("current", {})


def calcular_risco(dados):
    altura = dados.get("wave_height")
    periodo = dados.get("swell_wave_period")
    if periodo is None:
        periodo = dados.get("wave_period")

    if altura is None:
        return {
            "nivel": "SEM_DADOS",
            "descricao": "Sem dados de ondulação",
            "rgb": [0, 120, 255],
        }

    p = periodo if periodo is not None else 0.0

    if altura >= 1.5 or (altura >= 1.1 and p >= 12):
        return {"nivel": "VERMELHO", "descricao": "Risco Elevado", "rgb": [255, 0, 0]}
    elif altura >= 0.7 or (altura >= 0.4 and p >= 11):
        return {"nivel": "AMARELO", "descricao": "Atenção / Correntes", "rgb": [255, 200, 0]}

    return {"nivel": "VERDE", "descricao": "Condições Moderadas", "rgb": [0, 255, 0]}


def gerar_relatorio_json():
    resultado = {
        "atualizado_em": datetime.now().astimezone().isoformat(timespec="seconds"),
        "praias": {},
    }

    for praia_id, (nome, lat, lon) in PRAIAS.items():
        dados = obter_dados_mar(lat, lon)
        risco = calcular_risco(dados)
        periodo_final = dados.get("swell_wave_period") or dados.get("wave_period")

        resultado["praias"][praia_id] = {
            "nome": nome,
            "nivel": risco["nivel"],
            "descricao": risco["descricao"],
            "rgb": risco["rgb"],
            "metricas": {
                "altura_m": dados.get("wave_height"),
                "periodo_s": periodo_final,
                "direcao_graus": dados.get("wave_direction"),
            },
        }

    return resultado


if __name__ == "__main__":
    relatorio = gerar_relatorio_json()
    os.makedirs("data", exist_ok=True)
    caminho_saida = os.path.join("data", "estado_praias.json")

    with open(caminho_saida, "w", encoding="utf-8") as f:
        json.dump(relatorio, f, ensure_ascii=False, indent=2)

    print(json.dumps(relatorio, ensure_ascii=False, indent=2))