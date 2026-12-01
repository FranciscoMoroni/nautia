import requests

PRAIAS = {
    "Praia do Magoito": (38.8569, -9.4486),
    "Praia da Ursa": (38.7914, -9.4908),
    "Costa da Caparica (Sul)": (38.6220, -9.2340),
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

    # Nunca assumir 0.0 quando falta informação: sem altura válida não há como garantir segurança
    if altura is None:
        return "SEM DADOS"

    # Se não houver período, avaliamos só pela altura sem rebentar o programa
    p = periodo if periodo is not None else 0.0

    # Regras v0.2: o período longo só dispara LARANJA se houver também altura mínima relevante
    if altura >= 2.2 or (altura >= 1.5 and p >= 13):
        return "VERMELHO (Risco Alto)"
    elif altura >= 1.2 or (altura >= 0.8 and p >= 11):
        return "LARANJA (Perigo / Correntes)"
    elif altura >= 0.7 or (altura >= 0.4 and p >= 11):
        return "AMARELO (Atenção)"
    return "VERDE (Condições Moderadas)"


if __name__ == "__main__":
    for nome, (lat, lon) in PRAIAS.items():
        dados = obter_dados_mar(lat, lon)
        risco = calcular_risco(dados)
        print(f"=== {nome} ===")
        print(f"Altura da onda: {dados.get('wave_height')} m")
        print(f"Período da ondulação: {dados.get('swell_wave_period')} s")
        print(f"Direção da onda: {dados.get('wave_direction')}°")
        print(f"Estado Nautia: {risco}\n")