# 📈 Automated Market Risk Engine (Middle Office)

Um motor de cálculo paramétrico desenvolvido em Python para automatizar o monitoramento diário de risco de mercado de carteiras de Renda Fixa, integrando a extração de dados da B3 com ferramentas de visualização (Power BI).

## 🎯 Objetivo do Projeto
Simular a rotina técnica de uma área de Middle Office/Gestão de Riscos, automatizando:
1. Extração via API de preços históricos de ativos.
2. Cálculo de Volatilidade, **Value at Risk (VaR)** e **Stress Test**.
3. Verificação de enquadramento regulatório com base em limites de política interna.
4. Exportação estruturada para consumo de ferramentas de Business Intelligence (BI).

## ⚙️ Arquitetura e Tecnologias
* **Python (Pandas, NumPy):** Motor matemático e engenharia de dados.
* **yfinance:** Integração com a API do Yahoo Finance para extração de dados da B3 (ETFs de Renda Fixa Brasileira).
* **Power BI:** Consumo do dado tratado (`.csv`) para visualização executiva de risco e alocação de portfólio.
* **Git/GitHub:** Versionamento de código e boas práticas.

## 📊 Regras de Negócio (Política de Risco Simulada)
O script monitora continuamente se o portfólio ultrapassa os seguintes limites estabelecidos para fundos de Renda Fixa:
* **Limite de VaR:** 5.00% do PL (95% de Confiança).
* **Limite de Stress Test:** 10.00% do PL (Choque de 3x a Volatilidade).

## 🚀 Como funciona
Ao ser executado, o script (`risk_engine.py`) analisa a carteira, gera um alerta via terminal (indicando se há desenquadramento) e cospe a base de dados pronta para a tomada de decisão:

![Dashboard Preview](dashboard_preview.png)
*(Exemplo da base tratada pelo Python consumida diretamente pelo Power BI)*