# Devlog — Nautia

## 01-12-2026
- **Feito:** Estrutura inicial do repo (`src/`, `tests/`, `docs/`), recolha real via API Open-Meteo Marine (Magoito, Ursa, Caparica) e 7 testes unitários de cenários de risco (`v0.2`).

## 06/12/2026 — Integração IoT (ESP32) e Automação Cloud
- **Firmware ESP32 (`firmware/nautia_esp32.ino`):** Implementada leitura remota via HTTP/JSON diretamente do repositório público no GitHub, com controlo de LED RGB (NeoPixel) e sistema de tolerância a falhas (3 tentativas de *retry* com *timeout* de 10s).
- **Validação em Simulador:** Testado o ciclo completo no Wokwi (Wi-Fi $\rightarrow$ GitHub Raw JSON $\rightarrow$ LED RGB).
- **Automação (`.github/workflows/atualizar_praias.yml`):** Configurado pipeline no GitHub Actions para executar o `fetch_marine.py` automaticamente de hora a hora e atualizar o ficheiro `data/estado_praias.json`.